# Records of the revised edition corrected (29 November 2026)

Found by Claude Opus 5.5 (Anthropic) at effort max on 29 November 2026, while publishing the Bengali revision made
the same way, and corrected here:

- `upstream/content/`: 84 files of the English of `2e19d095` are stored with CRLF line ends in the upstream
  repository (OpenLogicProject/OpenLogic). The revision's copies had LF, so these 84 files were committed in a form
  whose bytes and git blobs are not the upstream's. They are now byte for byte as upstream: every one of the 722
  files has the git blob of the upstream tree at `2e19d095`. The text is unchanged.
- `units.jsonl`: `src_blob` and `src_sha256` are computed from those bytes (84 units change), and the file has
  LF line ends again, as before the revision.
- `provenance/SOURCE_MANIFEST.jsonl` still described the English of `9620cc73` although `olp-edition.toml` pins
  `2e19d095`. Every row now gives the commit, bytes and SHA-256 of the English of `2e19d095`, and
  `historical_checkout_sha256` the SHA-256 of the copy the revision worked from (the English of `2e19d095` as
  supplied to it, with LF line ends): in the rows received, this field is the hash of the working copy actually
  checked out (CRLF for the rows of `9620cc73`, LF for those of `1e960bef`). `source_manifest_sha256` in
  `olp-edition.toml` follows.

The Marathi text, the PDF and the TeX of release `complete-revised-2026-11-28` are not affected; the release's
editable-source ZIP is rebuilt from the corrected repository.
