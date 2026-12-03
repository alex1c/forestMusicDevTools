#!/usr/bin/env python3
"""Read-only ForestMusic portfolio inventory for Yandex Mobile Ads / AppMetrica."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(r"D:/petProject")
SKIP = re.compile(r"CursorFix|QA$|audit|phase3|seo|_archive|_ref", re.I)
KEEP = re.compile(r"RuStore|Rustore|rustore|forestMusicCalculatorTemplate", re.I)


def main () -> None:
	names = sorted(
		(
			p.name
			for p in ROOT.iterdir()
			if p.is_dir() and KEEP.search(p.name) and not SKIP.search(p.name)
		),
		key=str.lower,
	)
	print("repo|packageId|appVer|yandexRN|nativeResolved|metricaDecl|metricaResolved|metricaNative|manualInitPlugin")
	for name in names:
		pkg_path = ROOT / name / "package.json"
		if not pkg_path.exists():
			print(f"{name}|-|-|-|-|-|-|-|-")
			continue
		def read_json (path: Path):
			return json.loads(path.read_text(encoding="utf-8-sig"))

		pkg = read_json(pkg_path)
		deps = {**(pkg.get("dependencies") or {}), **(pkg.get("devDependencies") or {})}
		yandex = deps.get("yandex-mobile-ads", "-")
		metrica = deps.get("@appmetrica/react-native-analytics", "-")
		package_id = "-"
		ver = str(pkg.get("version") or "-")
		app_json = ROOT / name / "app.json"
		if app_json.exists():
			aj = read_json(app_json)
			expo = aj.get("expo") or {}
			android = expo.get("android") or {}
			package_id = android.get("package") or package_id
			ver = expo.get("version") or ver
		native = "-"
		nm = ROOT / name / "node_modules" / "yandex-mobile-ads" / "android" / "build.gradle"
		if nm.exists():
			text = nm.read_text(encoding="utf-8", errors="ignore")
			m = re.search(r"com\.yandex\.android:mobileads:([0-9.]+)", text)
			if m:
				native = m.group(1)
		metrica_resolved = "-"
		metrica_native = "-"
		amp = (
			ROOT
			/ name
			/ "node_modules"
			/ "@appmetrica"
			/ "react-native-analytics"
			/ "package.json"
		)
		if amp.exists():
			metrica_resolved = read_json(amp).get("version", "-")
		amg = (
			ROOT
			/ name
			/ "node_modules"
			/ "@appmetrica"
			/ "react-native-analytics"
			/ "android"
			/ "build.gradle"
		)
		if amg.exists():
			text = amg.read_text(encoding="utf-8", errors="ignore")
			m = re.search(
				r"io\.appmetrica\.analytics:analytics:([0-9.]+)",
				text,
			)
			if m:
				metrica_native = m.group(1)
		manual = (
			(ROOT / name / "plugins" / "withYandexAdsManualInit.js").exists()
			or (ROOT / name / "plugins" / "with-yandex-ads-manual-init.js").exists()
		)
		print(
			f"{name}|{package_id}|{ver}|{yandex}|{native}|{metrica}|{metrica_resolved}|{metrica_native}|{manual}"
		)


if __name__ == "__main__":
	main()
