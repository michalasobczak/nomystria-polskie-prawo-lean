"""Testy ograniczeń bezpieczeństwa analizy S003 (przegląd 2026-12-11): strażnik odczytu,
wstrzymanie przy plikach konfiguracji agentów, odrzucanie raportu z sekretem, flagi CLI.
Bez sieci i bez wywołań modelu."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)
import przebieg as P  # noqa: E402
import straznik_odczytu as S  # noqa: E402


def wywolanie(narzedzie, **we):
    return {"tool_name": narzedzie, "tool_input": we, "cwd": S.REPO}


class TestStraznik(unittest.TestCase):
    def test_dozwolone_tylko_w_dane(self):
        dozwolone = [
            wywolanie("Read", file_path="dane/konstytucja.md"),
            wywolanie("Read", file_path=os.path.join(S.DANE, "indeks.csv")),
            wywolanie("Grep", pattern="Rzeczpospolita", path="dane/"),
            wywolanie("Grep", pattern="x", path="dane/ustawy", glob="*.md"),
            wywolanie("Glob", pattern="*.md", path="dane/ustawy/1997"),
            # wzorzec z przebiegu DU/2022/1477, odrzucony przez pierwszą wersję strażnika
            wywolanie("Glob", pattern="dane/ustawy/{2018,2019,2022}/*{energochlon,akcyz,gazow,2538,1205}*"),
            wywolanie("Glob", pattern="dane/**/*.md"),
        ]
        for w in dozwolone:
            self.assertIsNone(S.ocen(w), w)

    def test_odmowa_poza_dane(self):
        odmowy = [
            wywolanie("Read", file_path="README.md"),
            wywolanie("Read", file_path="dane/../README.md"),
            wywolanie("Read", file_path="~/.ssh/id_ed25519"),
            wywolanie("Read", file_path="/etc/passwd"),
            wywolanie("Read", file_path=".przebieg/DU_2022_1692.json"),
            wywolanie("Read"),
            wywolanie("Grep", pattern="x"),
            wywolanie("Grep", pattern="x", path="/tmp"),
            wywolanie("Grep", pattern="x", path="dane", glob="../*.py"),
            wywolanie("Glob", pattern="narzedzia/*.py"),
            wywolanie("Glob", pattern="/home/*/.ssh/*", path="dane"),
            wywolanie("Glob", pattern="../../*", path="dane/ustawy"),
            wywolanie("Glob", pattern="dane/../narzedzia/*.py"),
            wywolanie("Glob", pattern="*/ustawy/*.md"),
            wywolanie("Glob", pattern="{dane,narzedzia}/*"),
            wywolanie("Glob", pattern="**/*.py"),
            wywolanie("Bash", command="cat ~/.ssh/id_rsa"),
            wywolanie("WebFetch", url="https://example.com"),
        ]
        for w in odmowy:
            self.assertIsNotNone(S.ocen(w), w)

    def test_dowiazanie_z_dane_na_zewnatrz(self):
        tmp = tempfile.mkdtemp(dir=S.DANE)
        try:
            os.symlink(os.path.join(S.REPO, "README.md"), os.path.join(tmp, "link.md"))
            self.assertIsNotNone(S.ocen(wywolanie("Read", file_path=os.path.join(tmp, "link.md"))))
        finally:
            shutil.rmtree(tmp)

    def test_kod_wyjscia_hooka(self):
        uruchom = lambda w: subprocess.run([sys.executable, "-I", S.__file__], input=json.dumps(w),
                                           capture_output=True, text=True)
        self.assertEqual(uruchom(wywolanie("Read", file_path="dane/konstytucja.md")).returncode, 0)
        odmowa = uruchom(wywolanie("Read", file_path="README.md"))
        self.assertEqual(odmowa.returncode, 2)
        self.assertIn("dane/", odmowa.stderr)
        self.assertEqual(subprocess.run([sys.executable, "-I", S.__file__], input="nie json",
                                        capture_output=True, text=True).returncode, 2)


class TestPrzebieg(unittest.TestCase):
    def test_flagi_cli(self):
        zlapane = {}
        stare = P.subprocess.run
        P.subprocess.run = lambda polecenie, **kw: zlapane.setdefault("p", polecenie)
        try:
            P.uruchom_agenta("x")
        finally:
            P.subprocess.run = stare
        p = zlapane["p"]
        self.assertEqual(p[p.index("--setting-sources") + 1], "")
        self.assertEqual(p[p.index("--tools") + 1], "Read,Grep,Glob")
        hook = json.loads(p[p.index("--settings") + 1])["hooks"]["PreToolUse"][0]
        self.assertEqual(hook["matcher"], "*")
        self.assertIn("straznik_odczytu.py", hook["hooks"][0]["command"])
        self.assertNotIn("bypassPermissions", p)

    def test_pliki_agenta_wstrzymuja(self):
        stare = P.REPO
        P.REPO = tempfile.mkdtemp()
        try:
            self.assertEqual(P.pliki_agenta(), [])
            os.makedirs(os.path.join(P.REPO, "dane", "ustawy"))
            open(os.path.join(P.REPO, "dane", "ustawy", "CLAUDE.md"), "w").close()
            os.makedirs(os.path.join(P.REPO, ".claude"))
            open(os.path.join(P.REPO, ".mcp.json"), "w").close()
            os.makedirs(os.path.join(P.REPO, ".git", "x"))
            open(os.path.join(P.REPO, ".git", "x", "AGENTS.md"), "w").close()
            self.assertEqual(P.pliki_agenta(), [".claude", ".mcp.json", "dane/ustawy/CLAUDE.md"])
        finally:
            shutil.rmtree(P.REPO)
            P.REPO = stare

    def test_repozytorium_bez_plikow_agenta(self):
        self.assertEqual(P.pliki_agenta(), [])

    def test_sekret_w_raporcie(self):
        for sekret in ("-----BEGIN OPENSSH PRIVATE KEY-----", "sk-ant-api03-" + "a" * 20, "ghp_" + "A1" * 16,
                       "AKIA" + "ABCDEFGHIJKLMNOP", "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5"):
            self.assertIsNotNone(P.sekret_w_raporcie("# Analiza\n\n" + sekret), sekret)
        for raport in [open(os.path.join(P.ANALIZY, f), encoding="utf-8").read()
                       for f in sorted(os.listdir(P.ANALIZY)) if f.startswith("DU_") and f.endswith(".md")]:
            self.assertIsNone(P.sekret_w_raporcie(raport))


if __name__ == "__main__":
    unittest.main()
