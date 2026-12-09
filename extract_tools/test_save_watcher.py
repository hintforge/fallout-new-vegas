"""Tests for save_watcher.py on SYNTHETIC saves built by build_fos_fixture.py.

CAVEAT, stated plainly: the fixtures are modelled on save_schema.md, not taken from a real save. No real save has been
read; the layout comes from public notes. Passing proves the reader agrees with the schema and with itself, and
that bad input is rejected cleanly. It does NOT prove a real New Vegas save parses.

    python extract_tools/test_save_watcher.py
"""
import contextlib
import io
import json
import os
import struct
import sys
import tempfile
import time
import unittest
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import save_watcher as sw  # noqa: E402
import build_fos_fixture as fx  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def put(self, name, data, mtime=None):
        p = self.dir / name
        p.write_bytes(data)
        if mtime is not None:
            os.utime(p, (mtime, mtime))
        return p

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sw.main(list(args))
        return code, out.getvalue(), err.getvalue()


class TestFields(Base):
    def check_defaults(self, s):
        self.assertEqual(s.status, "candidate")
        self.assertEqual(s.save_number, 7)
        self.assertEqual(s.player_name, "Courier")
        self.assertEqual(s.karma_title, "Drifter")
        self.assertEqual(s.level, 3)
        self.assertEqual(s.location, "Goodsprings")
        self.assertEqual(s.play_time, "000.11.50")
        self.assertEqual(s.play_time_seconds, 11 * 60 + 50)
        self.assertEqual(s.version, 0x30)
        self.assertEqual(s.language, "ENGLISH")
        self.assertEqual((s.screenshot["width"], s.screenshot["height"]), (16, 9))
        self.assertEqual(s.form_version, 0x1B)
        self.assertEqual(s.plugins, fx.MASTERS)
        self.assertEqual(s.notes, [])

    def test_separator_after_every_field(self):
        self.check_defaults(sw.summarize(self.put("Save 7 - Courier.fos", fx.build_fos(style="all"))))

    def test_no_separators(self):
        self.check_defaults(sw.summarize(self.put("a.fos", fx.build_fos(style="none"))))

    def test_separators_after_numbers_only(self):
        self.check_defaults(sw.summarize(self.put("a.fos", fx.build_fos(style="some"))))

    def test_header_size_matches_screenshot_start(self):
        data = fx.build_fos()
        s = sw.summarize(self.put("a.fos", data))
        self.assertEqual(sw.HEADER_START + s.header_size, s.screenshot["offset"])
        # fixture header with the sample strings is 141 bytes (the schema lists 137 or 141 in real samples)
        self.assertEqual(s.header_size, 141)

    def test_save_number_whose_first_byte_is_the_separator_byte(self):
        # 124 == 0x7C: ambiguity between "separator" and "first byte of the number"
        for style in ("all", "none", "some"):
            s = sw.summarize(self.put("a.fos", fx.build_fos(style=style, save_number=124, level=124)))
            self.assertEqual((s.save_number, s.level), (124, 124), style)
            self.assertEqual(s.plugins, fx.MASTERS, style)

    def test_empty_player_name_on_a_new_game(self):
        s = sw.summarize(self.put("a.fos", fx.build_fos(player_name="")))
        self.assertEqual(s.player_name, "")
        self.assertEqual(s.location, "Goodsprings")

    def test_non_ascii_name_and_pipe_in_text(self):
        s = sw.summarize(self.put("a.fos", fx.build_fos(player_name="Zoë", location="Primm | Casino")))
        self.assertEqual(s.player_name, "Zoë")
        self.assertEqual(s.location, "Primm | Casino")

    def test_other_play_time_text_kept_raw(self):
        s = sw.summarize(self.put("a.fos", fx.build_fos(play_time="12:34")))
        self.assertEqual(s.play_time, "12:34")
        self.assertIsNone(s.play_time_seconds)

    def test_no_plugins_and_many_plugins(self):
        self.assertEqual(sw.summarize(self.put("a.fos", fx.build_fos(plugins=[]))).plugins, [])
        many = ["Mod%03d.esp" % i for i in range(255)]
        self.assertEqual(sw.summarize(self.put("b.fos", fx.build_fos(plugins=many))).plugins, many)

    def test_header_size_wrong_is_read_with_a_note(self):
        data = bytearray(fx.build_fos())
        struct.pack_into("<I", data, 11, 100)           # wrong header size (140 would also be a valid reading: last separator absent)
        s = sw.summarize(self.put("a.fos", bytes(data)))
        self.assertEqual(s.player_name, "Courier")
        self.assertTrue(any("header_size" in n for n in s.notes))

    def test_plugin_size_wrong_gives_a_note_not_a_crash(self):
        data = fx.build_fos()
        ss = 15 + 141 + 16 * 9 * 3
        bad = bytearray(data)
        struct.pack_into("<I", bad, ss + 2, 9999)       # form version, sep, then the size field
        s = sw.summarize(self.put("a.fos", bytes(bad)))
        self.assertEqual(s.plugins, fx.MASTERS)
        self.assertTrue(any("plugin block size" in n for n in s.notes))

    def test_junk_after_the_plugin_list_is_ignored(self):
        s = sw.summarize(self.put("a.fos", fx.build_fos(tail=os.urandom(500))))
        self.assertEqual(s.plugins, fx.MASTERS)

    def test_full_size_screenshot_512_by_288(self):
        s = sw.summarize(self.put("a.fos", fx.build_fos(width=512, height=288)))
        self.assertEqual(s.screenshot["bytes"], 512 * 288 * 3)
        self.assertEqual(s.plugins, fx.MASTERS)


class TestRejects(Base):
    def err(self, data, name="a.fos"):
        with self.assertRaises(sw.SaveError) as cm:
            sw.summarize(self.put(name, data))
        return str(cm.exception)

    def test_wrong_extension(self):
        self.assertIn(".fos", self.err(fx.build_fos(), name="a.ess"))

    def test_fallout_4_magic(self):
        self.assertIn("Fallout 4", self.err(fx.build_fos(magic=b"FO4_SAVEGAME")))

    def test_skyrim_magic(self):
        self.assertIn("Skyrim", self.err(b"TESV_SAVEGAME" + b"\x00" * 200))

    def test_unknown_magic_and_empty_file(self):
        self.assertIn("not a Fallout save", self.err(b"NOTASAVEFILE" + b"\x00" * 200))
        self.assertIn("not a Fallout save", self.err(b""))
        self.assertIn("not a Fallout save", self.err(b"FO3"))

    def test_fallout_3_shaped_header_is_refused_plainly(self):
        msg = self.err(fx.build_fos(no_language=True))
        self.assertIn("Fallout 3", msg)

    def test_every_truncation_is_a_plain_error(self):
        data = fx.build_fos()
        end_of_screenshot = 15 + 141 + 16 * 9 * 3
        # every cut from the magic through the end of the screenshot, plus the cut right after it
        for cut in range(len(sw.MAGIC), end_of_screenshot + 1):
            with self.subTest(cut=cut):
                msg = self.err(data[:cut])
                self.assertTrue(msg)
                self.assertNotIn("Traceback", msg)
        self.assertIn("truncated", self.err(data[:end_of_screenshot]))
        self.assertIn("truncated", self.err(data[:100]))
        self.assertIn("truncated", self.err(data[:end_of_screenshot - 5]))

    def test_cut_inside_the_plugin_list_keeps_the_header(self):
        data = fx.build_fos()
        s = sw.summarize(self.put("a.fos", data[:15 + 141 + 16 * 9 * 3 + 40]))
        self.assertEqual(s.player_name, "Courier")
        self.assertIsNone(s.plugins)
        self.assertTrue(any("plugin list" in n for n in s.notes))

    def test_absurd_screenshot_size_is_rejected(self):
        data = bytearray(fx.build_fos())
        struct.pack_into("<I", data, 15 + 4 + 1 + 64 + 1, 60000)   # width field (style all)
        self.assertTrue(self.err(bytes(data)))

    def test_random_bytes_after_a_valid_magic_never_crash(self):
        import random
        rng = random.Random(1)
        for n in range(60):
            blob = b"FO3SAVEGAME" + bytes(rng.randrange(256) for _ in range(rng.randrange(0, 400)))
            try:
                sw.summarize(self.put("r.fos", blob))
            except sw.SaveError:
                pass


class TestScreenshot(Base):
    def test_png_matches_the_rgb_bytes(self):
        data = fx.build_fos(width=16, height=9)
        p = self.put("a.fos", data)
        s, raw, h = sw.read_save(p)
        w, ht, rgb = sw.screenshot_rgb(raw, h)
        self.assertEqual((w, ht, len(rgb)), (16, 9, 16 * 9 * 3))
        self.assertEqual(rgb, fx.screenshot(16, 9))
        png = sw.png_bytes(w, ht, rgb)
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        # walk the chunks, check CRCs, inflate IDAT, compare pixels
        pos, idat, ihdr = 8, b"", None
        while pos < len(png):
            ln, tag = struct.unpack_from(">I4s", png, pos)
            body = png[pos + 8:pos + 8 + ln]
            crc = struct.unpack_from(">I", png, pos + 8 + ln)[0]
            self.assertEqual(crc, zlib.crc32(tag + body) & 0xFFFFFFFF)
            if tag == b"IHDR":
                ihdr = struct.unpack(">IIBBBBB", body)
            if tag == b"IDAT":
                idat += body
            pos += 12 + ln
        self.assertEqual(ihdr, (16, 9, 8, 2, 0, 0, 0))
        rows = zlib.decompress(idat)
        self.assertEqual(len(rows), 9 * (1 + 16 * 3))
        self.assertEqual(b"".join(rows[y * 49 + 1:(y + 1) * 49] for y in range(9)), rgb)

    def test_cli_writes_the_png_to_the_chosen_folder(self):
        savedir = self.dir / "Saves"
        savedir.mkdir()
        (savedir / "Save 7.fos").write_bytes(fx.build_fos())
        out = self.dir / "shots"
        code, stdout, _ = self.run_main("--save-dir", str(savedir), "--screenshot", str(out))
        self.assertEqual(code, 0)
        self.assertTrue((out / "save_7.png").is_file())

    def test_screenshot_into_the_saves_folder_is_refused(self):
        savedir = self.dir / "Saves"
        savedir.mkdir()
        (savedir / "Save 7.fos").write_bytes(fx.build_fos())
        before = sorted(p.name for p in savedir.iterdir())
        code, stdout, _ = self.run_main("--save-dir", str(savedir), "--screenshot", str(savedir / "shots"))
        self.assertEqual(code, 1)
        self.assertIn("refusing", stdout)
        self.assertEqual(sorted(p.name for p in savedir.iterdir()), before)


class TestFinding(Base):
    def test_newest_by_modified_time_and_only_fos(self):
        now = time.time()
        self.put("old.fos", fx.build_fos(save_number=1), mtime=now - 500)
        self.put("new.fos", fx.build_fos(save_number=2), mtime=now - 100)
        self.put("newest.fos.bak", fx.build_fos(save_number=3), mtime=now)
        self.put("newest.nvse", b"NVSE", mtime=now)
        self.assertEqual(sw.find_latest_save([self.dir]).name, "new.fos")

    def test_no_saves_folder_missing_prints_one_line_exit_0(self):
        code, out, err = self.run_main("--save-dir", str(self.dir / "does_not_exist"))
        self.assertEqual(code, 0)
        self.assertEqual(len(out.strip().splitlines()), 1)
        self.assertIn("no saves yet", out)

    def test_no_saves_folder_empty(self):
        code, out, _ = self.run_main("--save-dir", str(self.dir))
        self.assertEqual((code, "no saves yet" in out), (0, True))

    def test_default_dirs_built_from_environment(self):
        old = {k: os.environ.get(k) for k in ("FNV_SAVE_DIR", "USERPROFILE")}
        try:
            os.environ.pop("FNV_SAVE_DIR", None)
            os.environ["USERPROFILE"] = str(self.dir)
            dirs = sw.default_save_dirs()
            self.assertEqual(dirs[0], self.dir / "Documents" / "My Games" / "FalloutNV" / "Saves")
            os.environ["FNV_SAVE_DIR"] = str(self.dir / "x")
            self.assertEqual(sw.default_save_dirs(), [self.dir / "x"])
        finally:
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    def test_source_has_no_hard_coded_user_path(self):
        src = (HERE.parent / "save_watcher.py").read_text(encoding="utf-8")
        user = os.environ.get("USERNAME") or os.environ.get("USER") or ""
        if user:
            self.assertNotIn(user.lower(), src.lower())
        self.assertNotRegex(src, r"[A-Za-z]:\\Users\\")

    def test_json_output_for_the_newest_save(self):
        self.put("Save 7.fos", fx.build_fos())
        code, out, err = self.run_main("--save-dir", str(self.dir))
        self.assertEqual(code, 0)
        d = json.loads(out)
        self.assertEqual((d["status"], d["level"], d["location"]), ("candidate", 3, "Goodsprings"))
        self.assertIn("candidates", err)

    def test_unreadable_newest_save_is_exit_2_with_plain_text(self):
        self.put("Save 8.fos", b"FO4_SAVEGAME" + b"\x00" * 100)
        code, out, _ = self.run_main("--save-dir", str(self.dir))
        self.assertEqual(code, 2)
        self.assertIn("Fallout 4", out)

    def test_all_keeps_readable_saves_beside_a_bad_one(self):
        now = time.time()
        self.put("good.fos", fx.build_fos(), mtime=now - 10)
        self.put("bad.fos", b"FO4_SAVEGAME" + b"\x00" * 100, mtime=now)
        code, out, _ = self.run_main("--save-dir", str(self.dir), "--all")
        self.assertEqual(code, 0)
        rows = json.loads(out)
        self.assertEqual(len(rows), 2)
        self.assertEqual({bool(r.get("error")) for r in rows}, {True, False})

    def test_saves_are_never_modified(self):
        p = self.put("a.fos", fx.build_fos(), mtime=1700000000)
        before = (p.read_bytes(), p.stat().st_mtime)
        sw.summarize(p)
        self.run_main("--save-dir", str(self.dir))
        self.assertEqual((p.read_bytes(), p.stat().st_mtime), before)
        self.assertEqual([x.name for x in self.dir.iterdir()], ["a.fos"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
