---
title: "Using your own fonts"
description: "A report can print in any font you have the files of: your company's typeface, a font for another alphabet, a font for numbers. The font goes into a font extension, which Jaspersoft Desktop makes for..."
---

# Using your own fonts

A report can print in any font you have the files of: your company's typeface, a font for another
alphabet, a font for numbers. The font goes into a **font extension**, which Jaspersoft Desktop
makes for you in its font extension editor: you give it the font files, save, and every report of
the workspace can use the font.

This page walks through it with **Source Sans Pro**, a free font (SIL Open Font License) of four
files: `SourceSansPro-Regular.ttf`, `SourceSansPro-Bold.ttf`, `SourceSansPro-Italic.ttf` and
`SourceSansPro-BoldItalic.ttf`. Any TrueType or OpenType font works the same way.

## Why a font extension, and not a font installed on your computer

A font installed on your computer is found by the designer and the preview on your computer, and
nowhere else. A font extension holds the font files themselves, so:

- **the report looks the same wherever it runs**: on a colleague's computer, in an application,
  on JasperReports Server. The text is measured with the same font everywhere, so a text that fits
  here fits there, line breaks included;
- **the PDF embeds the font**: the document shows as designed on any PDF reader, and the
  characters of any language print;
- **nothing has to be installed** on the computers and servers that run the report: the font
  travels with it.

A report that names a font of your system only is a report that fails, or prints in another font,
the day it runs somewhere else. [Fonts and PDF](fonts-and-pdf.md) says more about how the engine
finds its fonts.

Check the license of a font before you put it in an extension you share or deploy: most fonts
allow it, not all.

## 1. Create the font extension

Choose **Font Extension** in the **New** menu — the **+** at the top of the explorer, or a
right-click on a folder.

![The New menu, where a font extension is made](images/fonts-new.png)

The font extensions of a workspace are kept in its `fonts` folder, whichever folder you opened the
menu on: Jaspersoft Desktop makes `fonts/my-fonts` (then `my-fonts-2`, `my-fonts-3`…), with an
empty `fonts.xml` in it, already saved, and opens it in the editor.

An empty font extension explains what it is for, and waits for your font files.

![A new font extension, waiting for its font files](images/fonts-empty.png)

## 2. Add the font files

There are several ways in; use the one that suits where your files are:

- **drop** the font files — or a zip of them, or a folder — anywhere on the editor;
- **Choose files…** picks files of your computer;
- **Add a folder…** takes the fonts of a folder and of the folders in it;
- **Download from an address…** takes a zip of fonts, or one font file, from a web address;
- **Start with an empty font family** gives you a family to fill in by hand.

The same ways are in the **Add fonts** menu of the toolbar, once the font extension holds something.

The editor takes TrueType and OpenType files (`.ttf`, `.otf`), web fonts (`.woff`, `.woff2`,
`.eot`, `.svg`), and zips and folders of them. Nothing is written yet: what the files hold is shown
first, in **Import fonts**.

![The four files of Source Sans Pro, made into one family](images/fonts-import.png)

Each font file says which family it belongs to and which face it is, so the four files of Source
Sans Pro make one family, **Source Sans Pro**, with its **Regular**, **Bold**, **Italic** and
**Bold italic** faces. Untick a family you do not want. With **A folder for each family, next to
the fonts.xml** on, the files of each family go into a folder of their own; the line below it shows
where a file will be saved.

Press **Import** (the button counts the families you chose). The font files are copied into the
folder of the font extension, and the family is added to it.

## 3. Check the family

Select the family in the list on the left: its page shows the font as it prints, its faces, and
its settings.

![The Source Sans Pro family: its preview and its four faces](images/fonts-family.png)

- **Name** is the name reports use to ask for the font. It is the name the files give, and you
  can change it. If you do, the editor reminds you of the name the font file gives, with **Use this
  name** to go back to it.
- **Preview** draws the faces with the sample text and the size you choose.
- **Faces** has a tile for each of the four faces, with its file. Drop a font file on a tile to use
  it for that face. A family needs at least its **Regular** face as a TrueType or OpenType file:
  that is the one JasperReports draws the family with.

When the family has all it needs, a green note under the faces says that it is complete, and that
every report of the workspace uses it once the font extension is saved.

Below, three sections stay closed until you open them, or until one of them holds a problem:

- **Web fonts**: the files the HTML export gives the browsers, for each face.
- **PDF**: how the PDF export writes the text of the family. A family made from font files is set
  to the **Identity-H** encoding, which suits any Unicode font, and to **Embed the font in the
  PDF**: leave them so.
- **More settings**: hiding the family from the designer's font lists, the font other exporters
  should name instead of this one, and the locales the family is for.

![The PDF settings of the family](images/fonts-pdf.png)

What is wrong is said where it is: a family with no name, two families of the same name, a face
whose file is not a font or is the face of another family.

## 4. Save

Press **Save** (**Ctrl-S**, **⌘-S** on macOS). Saving does two things:

- it writes `fonts.xml`;
- it builds the font extension: `fonts/my-fonts/dist/my-fonts.jar`, which it puts on the class path
  of the workspace's reports (`JR-INF/context.xml`).

The first save that puts the font extension on that class path says so, with a message: the
reports of the workspace now use the fonts. Every save after that builds the jar again without one,
so a change to the font extension reaches the reports as soon as you save it.

![The font extension in the explorer, with the jar its save built](images/fonts-explorer.png)

If you change the font files in the folder yourself, or delete the `dist` folder, right-click the
folder of the font extension in the explorer and choose **Rebuild Font Extension**.

## 5. Use the font in a report

Open a report, select a text — a **Static Text** or a **Text Field** — and open the **Name** of its
font, on the **Text Field** or **Static Text** tab of **Properties**. The list has the fonts of the
font extensions first, under **Font extensions**, and the fonts of your computer after them, under
**System fonts**. A report that was already open has the new font too: there is no need to close it.

![The font Name of a text: the fonts of the extensions first](images/fonts-report-name.png)

Choose **Source Sans Pro**. To give the font to
many texts at once, select them all, or set it in a style (see
[Working with style templates](styles.md)).

Run the preview: the report prints in the new font, and so do its exports. In PDF, the font is
embedded in the document.

![The report in the preview: its title in Source Sans Pro](images/fonts-report-preview.png)

## Use the fonts outside this workspace

The jar the save builds is for the reports of this workspace. For an application, a server or
another workspace, export the font extension as a jar: **Export as a font extension jar** in the
toolbar, or **Export as a jar…** in the note of a complete family.

![Exporting the font extension as a jar](images/fonts-export.png)

- **What goes in the jar**: the families and font sets to export, or **All**.
- **Save to**: **This workspace**, at a path you choose, or **This computer**, as a download.
  Saved in a `JR-INF/lib` folder of the workspace, the jar can be put on the class path of that
  folder's reports at once.
- **Extension identifier** names the folder of the fonts inside the jar: two font extensions on the
  same class path need different identifiers.

Where the jar goes then:

- **An application** puts it on its class path, with JasperReports.
- **JasperReports Server** uses the fonts of a jar only when the jar is a resource of the report unit
  that runs the report, or when an administrator installs it in the server's `WEB-INF/lib`. See
  [Working with JasperReports Server](jasperreports-server.md).

## Font sets: several fonts for one text

A font has drawings for some alphabets only. A **font set** is a list of families used as one font:
each character is drawn with the first family of the set that has it. A set of a Latin font and a
font for Chinese, for example, prints a text that mixes both.

Make one with **Add fonts** › **A font set of the selected families** (or **An empty font set**),
then drag families into it; their order in the set is the order they are tried in. The **Primary
family** gives the size and the line height of the text. A report names the set as it names a
family, in the **Name** of the font.

## The file itself

The **Source** tab shows `fonts.xml` as XML, and every change made in **Design** is written there.
A font extension made by hand, or in Jaspersoft Studio, opens in the same editor. A `fonts.xml` kept
outside the `fonts` folder of the workspace can still be edited and exported as a jar, but the
reports of the workspace do not see it: the editor says so.
