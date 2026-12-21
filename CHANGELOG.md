# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

<!-- insertion marker -->
## [1.5.2](https://github.com/mkdocstrings/griffe2md/releases/tag/1.5.2) - 2026-12-21

<small>[Compare with 1.5.1](https://github.com/mkdocstrings/griffe2md/compare/1.5.1...1.5.2)</small>

### Bug Fixes

- Fix annotation leaking into next parameter ([14ab4bf](https://github.com/mkdocstrings/griffe2md/commit/14ab4bf58b7355ab8a84e11293ece569a1e9b5da) by Timothée Mazzucotelli). [Issue-30](https://github.com/mkdocstrings/griffe2md/issues/30)

## [1.5.1](https://github.com/mkdocstrings/griffe2md/releases/tag/1.5.1) - 2026-10-06

<small>[Compare with 1.5.0](https://github.com/mkdocstrings/griffe2md/compare/1.5.0...1.5.1)</small>

### Build

- Drop support for Python 3.10 ([349eb65](https://github.com/mkdocstrings/griffe2md/commit/349eb65e142446623c2a83abea41a764c1d2c9e8) by Timothée Mazzucotelli).

## [1.5.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.5.0) - 2026-03-12

<small>[Compare with 1.4.0](https://github.com/mkdocstrings/griffe2md/compare/1.4.0...1.5.0)</small>

### Features

- Allow specifying mdformat extensions ([97c3f57](https://github.com/mkdocstrings/griffe2md/commit/97c3f573debb733d37bc8542afa6ebb2b152db96) by Deven Mistry). [Issue-23](https://github.com/mkdocstrings/griffe2md/issues/23), [PR-27](https://github.com/mkdocstrings/griffe2md/pull/27)

### Bug Fixes

- Specify UTF8 encoding for output ([a36f7f3](https://github.com/mkdocstrings/griffe2md/commit/a36f7f3941a283d4adf0b0f4bc0f21b29b840bd8) by Timothée Mazzucotelli). [Issue-26](https://github.com/mkdocstrings/griffe2md/issues/26)

## [1.4.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.4.0) - 2026-03-06

<small>[Compare with 1.3.4](https://github.com/mkdocstrings/griffe2md/compare/1.3.4...1.4.0)</small>

### Features

- Improve spacing in templates directly ([58e7126](https://github.com/mkdocstrings/griffe2md/commit/58e7126435573b18b040a2f22c71d29d99126c38) by Timothée Mazzucotelli). [Issue-19](https://github.com/mkdocstrings/griffe2md/issues/19)

### Code Refactoring

- Don't format code with mdformat by default ([6b8928f](https://github.com/mkdocstrings/griffe2md/commit/6b8928f00119c4b149e597690fe03f2e053ce077) by Timothée Mazzucotelli). [Issue-19](https://github.com/mkdocstrings/griffe2md/issues/19)
- Mark configuration typed dict as non-total ([3636cab](https://github.com/mkdocstrings/griffe2md/commit/3636cab3bd6546482b11393b29c2cb8445dd7a7f) by Timothée Mazzucotelli).

## [1.3.4](https://github.com/mkdocstrings/griffe2md/releases/tag/1.3.4) - 2026-02-20

<small>[Compare with 1.3.3](https://github.com/mkdocstrings/griffe2md/compare/1.3.3...1.3.4)</small>

### Build

- Depend on griffelib instead of griffe ([5c9b7e0](https://github.com/mkdocstrings/griffe2md/commit/5c9b7e02cf4deb1f4aa317379f4a13d5a1492e96) by Timothée Mazzucotelli).

## [1.3.3](https://github.com/mkdocstrings/griffe2md/releases/tag/1.3.3) - 2026-02-05

<small>[Compare with 1.3.2](https://github.com/mkdocstrings/griffe2md/compare/1.3.2...1.3.3)</small>

### Bug Fixes

- Remove extra `}}` in Jinja template ([cb8aeaf](https://github.com/mkdocstrings/griffe2md/commit/cb8aeaf9d230c9b702f002a9bb5cb8e85dd9a83b) by Timothée Mazzucotelli). [Issue-24](https://github.com/mkdocstrings/griffe2md/issues/24)
- Escape pipes in table cells ([0e1da47](https://github.com/mkdocstrings/griffe2md/commit/0e1da47fad72b2bf16390358dfc68ec76a13f204) by Timothée Mazzucotelli). [Issue-22](https://github.com/mkdocstrings/griffe2md/issues/22)

## [1.3.2](https://github.com/mkdocstrings/griffe2md/releases/tag/1.3.2) - 2025-11-20

<small>[Compare with 1.3.1](https://github.com/mkdocstrings/griffe2md/compare/1.3.1...1.3.2)</small>

### Bug Fixes

- Revert passing options to mdformat ([ab1561d](https://github.com/mkdocstrings/griffe2md/commit/ab1561d43511541f9b9dd8e82e92a1d597f6bbf8) by Timothée Mazzucotelli).

## [1.3.1](https://github.com/mkdocstrings/griffe2md/releases/tag/1.3.1) - 2025-11-20

<small>[Compare with 1.3.0](https://github.com/mkdocstrings/griffe2md/compare/1.3.0...1.3.1)</small>

### Bug Fixes

- Don't try using the mdformat tables extension ([859c3c6](https://github.com/mkdocstrings/griffe2md/commit/859c3c66984c48f2fe5c3c39909527ef60079486) by Timothée Mazzucotelli).

## [1.3.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.3.0) - 2025-11-20

<small>[Compare with 1.2.6](https://github.com/mkdocstrings/griffe2md/compare/1.2.6...1.3.0)</small>

### Features

- Add parameter to prevent formatting Markdown with mdformat ([8cfd626](https://github.com/mkdocstrings/griffe2md/commit/8cfd626ee995d4764d876d5300ad5486a4ab09e2) by Timothée Mazzucotelli). [Issue-18](https://github.com/mkdocstrings/griffe2md/issues/18)

## [1.2.6](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.6) - 2025-11-10

<small>[Compare with 1.2.5](https://github.com/mkdocstrings/griffe2md/compare/1.2.5...1.2.6)</small>

### Bug Fixes

- Replace newlines with `<br>` tags in table descriptions ([afd7ef0](https://github.com/mkdocstrings/griffe2md/commit/afd7ef0856c317064281d5ab3490e4d0ea437142) by Timothée Mazzucotelli). [Issue-16](https://github.com/mkdocstrings/griffe2md/issues/16)

## [1.2.5](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.5) - 2025-10-02

<small>[Compare with 1.2.4](https://github.com/mkdocstrings/griffe2md/compare/1.2.4...1.2.5)</small>

### Bug Fixes

- Mark admonition as containing Markdown, add newlines for readability/parsers ([08d8051](https://github.com/mkdocstrings/griffe2md/commit/08d8051faa7763fb6bf1bd82ae6d26931189251b) by Timothée Mazzucotelli). [Issue=15](https://github.com/mkdocstrings/griffe2md/issues/15)

## [1.2.4](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.4) - 2025-09-24

<small>[Compare with 1.2.3](https://github.com/mkdocstrings/griffe2md/compare/1.2.3...1.2.4)</small>

### Build

- Depend on Griffe 1.14 ([ba2595f](https://github.com/mkdocstrings/griffe2md/commit/ba2595f2dc6d13698b5c78dc04346ecf1a77f24e) by Timothée Mazzucotelli).

### Bug Fixes

- Support Griffe loader options, correctly pass them to the loader ([8b4363b](https://github.com/mkdocstrings/griffe2md/commit/8b4363becd8ea8b1366e813ecee595ad680eb567) by Timothée Mazzucotelli). [Issue-13](https://github.com/mkdocstrings/griffe2md/issues/13)
- Fix table rendering issue (no newline after separation or between items) ([cfe0f3d](https://github.com/mkdocstrings/griffe2md/commit/cfe0f3de8564b7ebd56d3e6293e681cc3ff08cb0) by Timothée Mazzucotelli).

## [1.2.3](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.3) - 2025-09-09

<small>[Compare with 1.2.2](https://github.com/mkdocstrings/griffe2md/compare/1.2.2...1.2.3)</small>

### Bug Fixes

- De-duplicate summary sections when they already exist in the docstring ([6133b2a](https://github.com/mkdocstrings/griffe2md/commit/6133b2af1e404f97c8a5154d22988bdb52982599) by Timothée Mazzucotelli). [Issue-12](https://github.com/mkdocstrings/griffe2md/issues/12)

## [1.2.2](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.2) - 2025-08-24

<small>[Compare with 1.2.1](https://github.com/mkdocstrings/griffe2md/compare/1.2.1...1.2.2)</small>

### Bug Fixes

- Always wrap headings in backticks ([e9de94f](https://github.com/mkdocstrings/griffe2md/commit/e9de94f4f69626537c2316e32d777ecd963e1486) by Timothée Mazzucotelli). [Issue-11](https://github.com/mkdocstrings/griffe2md/issues/11)
- Remove extra new lines in attribute headings, and don't render attribute values in headings ([f6d962d](https://github.com/mkdocstrings/griffe2md/commit/f6d962db5882dcc1c5d0d307891cff2e976c182e) by Timothée Mazzucotelli). [Issue-11](https://github.com/mkdocstrings/griffe2md/issues/11)

## [1.2.1](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.1) - 2025-08-19

<small>[Compare with 1.2.0](https://github.com/mkdocstrings/griffe2md/compare/1.2.0...1.2.1)</small>

### Build

- Update entrypoint to avoid deprecation warning ([850ec71](https://github.com/mkdocstrings/griffe2md/commit/850ec7139cc03495823e2be218c4f2777c5ac009) by Timothée Mazzucotelli).

## [1.2.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.2.0) - 2025-08-19

<small>[Compare with 1.1.0](https://github.com/mkdocstrings/griffe2md/compare/1.1.0...1.2.0)</small>

### Features

- Read config from config file or pyproject.toml ([c29e483](https://github.com/mkdocstrings/griffe2md/commit/c29e4834746859315b0ecc0633b091f80fc1c479) by Rafal Krupinski). [Issue-8](https://github.com/mkdocstrings/griffe2md/discussions/8), [PR-10](https://github.com/mkdocstrings/griffe2md/pull/10)

### Code Refactoring

- Move modules under internal folder, re-expose API from top-level ([151a6ef](https://github.com/mkdocstrings/griffe2md/commit/151a6efe1567bea4d334f4980af03b9bee3b277c) by Timothée Mazzucotelli).

## [1.1.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.1.0) - 2025-02-11

<small>[Compare with 1.0.2](https://github.com/mkdocstrings/griffe2md/compare/1.0.2...1.1.0)</small>

### Build

- Drop support for Python 3.8 ([823936b](https://github.com/mkdocstrings/griffe2md/commit/823936beb2bdf8eaf9e6724a16079c71aaf11d42) by Timothée Mazzucotelli).

### Features

- Allow passing partial configuration to relevant functions ([4f7682e](https://github.com/mkdocstrings/griffe2md/commit/4f7682ec0952b93b2d08b6513075e2bee13f37c6) by Timothée Mazzucotelli).

## [1.0.2](https://github.com/mkdocstrings/griffe2md/releases/tag/1.0.2) - 2024-09-27

<small>[Compare with 1.0.1](https://github.com/mkdocstrings/griffe2md/compare/1.0.1...1.0.2)</small>

### Bug Fixes

- Fix spacing around `=` and `->` ([e62d67c](https://github.com/mkdocstrings/griffe2md/commit/e62d67c8e1e6a150862390ac2878bfcade6abb59) by Timothée Mazzucotelli). [Issue-1](https://github.com/mkdocstrings/griffe2md/issues/1)

## [1.0.1](https://github.com/mkdocstrings/griffe2md/releases/tag/1.0.1) - 2024-08-15

<small>[Compare with 1.0.0](https://github.com/mkdocstrings/griffe2md/compare/1.0.0...1.0.1)</small>

### Build

- Depend on Griffe 0.49 ([e7fef87](https://github.com/mkdocstrings/griffe2md/commit/e7fef8732f2ffb52706967b9fa828261aedf9380) by Timothée Mazzucotelli).

### Code Refactoring

- Update code for Griffe 0.49 ([b321b39](https://github.com/mkdocstrings/griffe2md/commit/b321b3980e5ee2524c8f2db95c19ba897ad658b9) by Timothée Mazzucotelli).

## [1.0.0](https://github.com/mkdocstrings/griffe2md/releases/tag/1.0.0) - 2024-01-03

<small>[Compare with first commit](https://github.com/mkdocstrings/griffe2md/compare/d92385072e50ec53f4def83371884bf4558cb9a5...1.0.0)</small>

### Dependencies

- Bump required Griffe version to 0.36 ([7fd172e](https://github.com/mkdocstrings/griffe2md/commit/7fd172e92160154d0ecae8a94264bd5d31553510) by Timothée Mazzucotelli).

### Features

- Resolve external aliases pointing to objects in corresponding private packages (`ast.AST` -> `_ast.AST`) ([5630fdf](https://github.com/mkdocstrings/griffe2md/commit/5630fdf20606534c49eea1d2a31f6cc7f5945d60) by Timothée Mazzucotelli).
- Support latest Griffe, add auto-summaries and cross-references ([e744fac](https://github.com/mkdocstrings/griffe2md/commit/e744fac35a2dc13126fada91c35f50158c43938f) by Timothée Mazzucotelli).
- Add initial rendering feature ([d6e23ad](https://github.com/mkdocstrings/griffe2md/commit/d6e23ad5cd3dd87696fa43bdf110f9fbaa89cad9) by Timothée Mazzucotelli).

### Bug Fixes

- Use all members as well when not grouping by category ([b7086c7](https://github.com/mkdocstrings/griffe2md/commit/b7086c78cb5e91fb78c098c8103b83253c48620e) by Timothée Mazzucotelli).
- Never fail when trying to format code with Black ([940aa7a](https://github.com/mkdocstrings/griffe2md/commit/940aa7a6561e35bdeb71647daf9b8680850db81f) by Timothée Mazzucotelli).
- Add back logger to rendering module ([29ff6f8](https://github.com/mkdocstrings/griffe2md/commit/29ff6f8602d779132db20438b6d8aa61071d0430) by Timothée Mazzucotelli).
- Don't import stuff from mkdocstrings ([1108a3f](https://github.com/mkdocstrings/griffe2md/commit/1108a3f3eb324009a23d9598ba67053bcb93ec90) by Timothée Mazzucotelli).
- Add missing jinja2 dependency ([4b9067b](https://github.com/mkdocstrings/griffe2md/commit/4b9067ba2df89a3470f2cab9ddad673191efac47) by Timothée Mazzucotelli).

### Code Refactoring

- Never use full path in separate signatures ([ddfeac4](https://github.com/mkdocstrings/griffe2md/commit/ddfeac4b169acb86fdf128c233fe9c324d94d919) by Timothée Mazzucotelli).
- Use `html_links` option, stop using Textual click links ([f916d90](https://github.com/mkdocstrings/griffe2md/commit/f916d90c844e6e41304db4ca62418cc345af2a74) by Timothée Mazzucotelli).
