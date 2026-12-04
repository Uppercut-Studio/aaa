# Maintaining @@@

Edit root SKILL.md only. Keep name aaa and display name @@@ stable. Do not edit skills/aaa/SKILL.md separately; it is generated. Update VERSION and plugin.json together, add CHANGELOG.md notes, then run:

```sh
python scripts/build_release.py
```

The builder updates the plugin skill copy, plain text, two downloads and checksums. It fails if their content differs. Commit generated files with the source. Six READMEs share navigation and a setup request in their own language. Keep the first screen short.

downloads/aaa.zip is the combined skill/plugin package. downloads/aaa-skill.zip is the minimal skill. downloads/manifest.json records version, canonical hash and artifact hashes. These stable URLs work without waiting for a GitHub Release.

The Publish release workflow builds the same packages. Run it when publishing a release for subscriber notifications. It refuses to overwrite existing tags. If Actions is unavailable, publish source and downloads first and report that Release notifications have not been sent. Do not call an unpublished release live.

For an existing account plugin, discover its exact ID, inspect files and update the same plugin using its observed release ID. Preserve sharing, custom additions and identity. Record private account IDs outside the public repository. A GitHub update does not automatically change a manually imported user copy.

Before shipping: validate archives; parse JSON/YAML; confirm all copies are identical; test import in the available target host; check one interrupted-task invocation where possible. Record what was actually tested in REVIEW.md. Never equate package acceptance with verified invocation in every app.

The @@@ command is a convention. Never claim global exclusivity or change other people's plugins to eliminate a conflict.
