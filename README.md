# MyWord
A student-friendly Word and PDF editor with browser, Windows, and Android builds.

## What you can do

- **Write and format:** Start in Simple mode, or open **More tools** for fonts, headings, lists, tables, images, and page layout. Import an existing Word (.docx) file or export your work as .docx.
- **Study with PDFs:** Open **Edit PDF** to highlight readings, type answers on worksheets, and draw with a finger or mouse. Save an annotated copy without changing the original. A sample worksheet is built in.
- **Keep drafts on your device:** Word drafts autosave in the browser or app you’re using. They don’t sync between devices. PDF notes aren’t autosaved, so save a copy before closing.

## Source and setup

The complete source is in [MyWord-source.zip](./MyWord-source.zip). Download and extract it, then open a terminal inside the extracted `MyWord` folder. With Node.js 22.16+ and Python 3 installed, run:

```sh
npm install --ignore-scripts
npm run vendor
npm test
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open <http://127.0.0.1:8080>. Select **Edit PDF → Try a sample worksheet** to test PDF tools without supplying a file.

The native build notes are in `native/README.md` inside the ZIP. The Windows setup offers an optional desktop shortcut. The repository archive contains source code, not installer binaries.
