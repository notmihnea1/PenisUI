# PenisUI Overlays & Patches

- `device/xiaomi/lavender/lineage_lavender.mk` — Sets `lineage.updater.uri` for OTA checks.
- `patches/device_xiaomi_lavender.patch` — Redmi Note 7 (`lavender`) device/tree changes.
- `patches/vendor_lineage.patch` — LineageOS vendor/build metadata (`1.1.4`).
- `patches/build_release.patch` — Release/build configuration changes.
- `patches/packages_apps_TvSettings.patch` — String/UI copy overrides.
- `overlays/Settings/src/com/android/settings/homepage/PenisCards.java` — Dynamic Material You card & icon-circle decoration.
- `scripts/apply_branding.sh` & `scripts/penisui_settings.py` — Branding and Settings tweaks.
- `ota/lavender_UNOFFICIAL.json` — Static OTA manifest consumed by `lineage.updater.uri`.
