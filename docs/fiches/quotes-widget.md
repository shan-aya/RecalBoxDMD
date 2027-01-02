# 21. 💬 Quotes, jokes and quizzes

**🇬🇧 English** · [🇫🇷 Français](quotes-widget.fr.md) · [🇪🇸 Español](quotes-widget.es.md)

> The **Quotes** widget shows a quote, a joke, a riddle or a quiz question, scrolling vertically, drawn from a **theme**. A theme is a simple text file: one entry per line. You can edit the supplied themes, create your own, import some, or restore them.

▶️ **Watch the video**: <https://youtu.be/uxiKZuTZIgk?t=86>

*Screenshots use the **stable** version.*

## 1 · Turn the widget on

**Widgets & Clock** page → **Quotes** row. The mode (*Disabled / Instead of / In addition to*) is set like for the other widgets. The "duration" here is a **number of quotes** per run (1 to 10, 1 by default). The small "All themes" menu under the row lists the themes to tick: only ticked themes are drawn (none ticked = all themes). The **Quotes** button opens the management page.

## 2 · The Quotes page

![The Quotes page](img/citations/en/page_quotes.png)

The header text sums up the rules. The "**Themes for this language**" list shows each theme with its number of entries and its size. Six themes are supplied: **biscuit-chinois** (fortune cookie), **blagues** (jokes), **citations-celebres** (famous quotes), **devinettes** (riddles), **quiz-jeux-video** (video game quiz) and **quiz-retrogaming** (retro gaming quiz). Their content follows the language of the DMD.

| Button | What it does |
|---|---|
| **Edit** | Loads the theme into the editor below (name + text). |
| **Delete** | Deletes the theme. |
| **Restore the original themes** | Puts the supplied themes back (useful after a deletion). Files with the same name are replaced. |

### The editor

- **Theme name**: for example "jokes".
- **Quotes (one per line)**: the text. The "N quote(s)" counter updates as you type.
- **Import a .txt file**: loads a text file (64 KB at most).
- **Save** (right of the editor): saves this theme.
- The buttons at the bottom: **Save**, **Back to widgets**, **Resume DMD**.

You can also drop `.txt` files yourself in the `/widgets/quotes/` folder of the DMD's SD card (one sub-folder per language, for example /widgets/quotes/en/).

## 3 · Writing an entry: the three formats

| Format | Example | Result on the DMD |
|---|---|---|
| Quote | `Knowledge is a weapon. \| An author` | The quote, then the author. |
| Riddle | `What does a cold pixel say? \| Brrr-ightness` | The question, a **pause**, then the answer. The text must end with "?". |
| Quiz | `Which hero wears a green hat? \| Mario / Link / Sonic \| 2` | The question, **2 or 3 choices** separated by ` / ` (with spaces), then ` \| ` and the **number of the right answer, counting from 1** (here 2 = Link). A blue countdown bar scrolls, then the right answer turns **green** and stays underlined. A quiz is recognized by the word "quiz" in the **theme name**. |

**Accents are converted** (the DMD font has none): "é" will show as "e".

![A quote on the DMD](img/citations/en/dmd_citation.png)
![A quiz on the DMD](img/citations/en/dmd_quiz.png)

## 4 · It doesn't work?

### Nothing shows up
The widget is disabled, or no theme is ticked in the "N themes" menu of the Widgets page.

### My imported file is refused
It is over 64 KB: split it into several themes.

### I deleted a supplied theme
**Restore the original themes**.

### A line displays badly
Check the `|` separator and that riddles end with "?".

→ To go further: the "Widgets" guide.
