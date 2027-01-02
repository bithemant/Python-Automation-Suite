# Python Automation Suite

A collection of 25 standalone Python scripts for everyday automation and utility tasks — file handling, data conversion, web scraping, system utilities and small productivity tools.

## What it does

Each script does one job and runs on its own. Pick a script, install whatever library it needs, and run it with Python. The scripts cover practical scripting: converting files, scraping web pages, sending bulk email, organising folders, watching the system, and more.

## Scripts

| Script | What it does |
|---|---|
| `CLI Todo App.py` | Command-line to-do list app (built with Click) |
| `Calculate Your Age.py` | Age, leap-year and month-days helper functions |
| `Capture Screenshots At Regular Intervals of Time.py` | Takes screenshots on a timer (pyautogui) |
| `Convert JSON to CSV.py` | Converts a JSON file to CSV |
| `Create a simple stopwatch.py` | Stopwatch with a Tkinter GUI |
| `Currency Converter.py` | Currency converter script |
| `Decimal to Binary converter.py` | Converts decimal numbers to binary |
| `Encrypt and Decrypt Texts.py` | AES text encryption and decryption (pycryptodome) |
| `Fetch all links from a given webpage.py` | Extracts every link from a web page (requests + BeautifulSoup) |
| `Find IMDB Ratings.py` | Looks up IMDB ratings and genres for films in a folder and saves them to CSV |
| `Get the IP Address and Hostname of A Website.py` | Resolves a website to its IP address and hostname |
| `Image Watermarking.py` | Adds a watermark to an image (Pillow) |
| `Low Battery Notification.py` | Warns when the laptop battery is low (psutil + plyer) |
| `Organized download folder with different categories.py` | Sorts a downloads folder into categories |
| `Password Generator.py` | Generates random passwords |
| `Python script to compress folders and files.py` | Compresses folders and files into a zip archive |
| `Scrap and Download all images from the WEB Page.py` | Downloads all images from a web page (Selenium + BeautifulSoup) |
| `Send Emails in Bulk From CSV File.py` | Sends bulk emails from a CSV list (smtplib) |
| `Snapshot of The Given Website.py` | Takes a screenshot of a website (Selenium + ChromeDriver) |
| `Split Files Into Chunks.py` | Splits files into smaller chunks (pandas) |
| `String search from multiple files.py` | Searches for a string across multiple files |
| `Terminal Progress Bar.py` | Terminal progress bar demo (tqdm) |
| `Text To Speech.py` | Converts text to speech (gTTS) |
| `Web Scrapping Youtube Comment.py` | Scrapes YouTube comments (Selenium) |
| `Wifi Password Ejector.py` | Retrieves saved Wi-Fi passwords on the machine (Windows) |

## Browse by task

- **Files and folders:** `Convert JSON to CSV.py`, `Organized download folder with different categories.py`, `Python script to compress folders and files.py`, `Split Files Into Chunks.py`, `String search from multiple files.py`, `Image Watermarking.py`
- **Web scraping and the web:** `Fetch all links from a given webpage.py`, `Find IMDB Ratings.py`, `Scrap and Download all images from the WEB Page.py`, `Web Scrapping Youtube Comment.py`, `Snapshot of The Given Website.py`, `Get the IP Address and Hostname of A Website.py`
- **System utilities:** `Capture Screenshots At Regular Intervals of Time.py`, `Low Battery Notification.py`, `Wifi Password Ejector.py`, `Terminal Progress Bar.py`
- **Everyday productivity:** `CLI Todo App.py`, `Create a simple stopwatch.py`, `Password Generator.py`, `Calculate Your Age.py`, `Decimal to Binary converter.py`, `Text To Speech.py`
- **Communication and data:** `Send Emails in Bulk From CSV File.py`, `Currency Converter.py`, `Encrypt and Decrypt Texts.py`

## Tech stack

- Python 3 (standard library for most scripts)
- Third-party libraries used across the suite: `requests`, `beautifulsoup4`, `pandas`, `Pillow`, `selenium`, `pyautogui`, `click`, `pycryptodome`, `tqdm`, `gtts`, `psutil`, `plyer`, `chromedriver-binary`, `tkinter`

## How to run

Install the libraries the scripts use:

```bash
pip install -r requirements.txt
```

Each script is standalone, so you can also install only the library a single script needs — check its imports at the top of the file.

Then run any script directly, for example:

```bash
python "Password Generator.py"
python "Convert JSON to CSV.py"
```

Each script is standalone — no setup or server needed. Some scripts ask for input when they run (for example a file path or a website URL).

## Example runs

A few scripts, run exactly as written:

- `Password Generator.py` — prints a 16-character password made of letters, digits and punctuation, generated with `secrets` (no input needed):

```bash
python "Password Generator.py"
# e.g. k7#Qw9!xZ2@Lp4&Mn
```

- `Convert JSON to CSV.py` — reads `input.json` from the same folder (a list of objects) and writes `output.csv` next to it. The CSV columns are taken from the objects' keys in the order they first appear, missing keys are left blank, and values containing commas or quotes are quoted so they stay in one column:

```bash
python "Convert JSON to CSV.py"
```

- `CLI Todo App.py` — a Click app that keeps tasks in `todo.txt` in the same folder (the file is created automatically on the first `add`, so there is nothing to set up first). List, add and finish tasks with:

```bash
python "CLI Todo App.py" tasks
python "CLI Todo App.py" add
python "CLI Todo App.py" done
```

The `add` command prompts for the task text; `done` prompts for the task ID shown by `tasks`.

- `Terminal Progress Bar.py` — batch-resizes the images in a folder, showing a tqdm progress bar as it goes. It prompts for the folder path and the target size, and saves the resized copies as `.jpg` files in a `resize/` subfolder inside that folder:

```bash
python "Terminal Progress Bar.py"
# Enter Path to images : C:/Users/you/Pictures
# Size Height , Width : 800,600
# Resizing Completed!
```

Resizing uses Pillow's `Image.Resampling.LANCZOS` filter, so it works on Pillow 10 and later (the old `Image.ANTIALIAS` name was removed there).

## File scripts: inputs and outputs

Four file-handling scripts, with exactly what they read and write:

- `Encrypt and Decrypt Texts.py` — pass the text as a command-line argument. It encrypts it with AES in CFB mode (pycryptodome) using the 16-byte key hardcoded in the file, decrypts it again in the same run to show the round trip, prints the key, IV, ciphertext and decrypted text, and writes the ciphertext (without the IV) to `encrypted.bin` in the current folder. Because the key is in the source, treat this as a learning demo, not a way to protect real secrets:

```bash
python "Encrypt and Decrypt Texts.py" "hello world"
```

- `Split Files Into Chunks.py` — pass a CSV (or `.txt`) file and the number of rows per chunk. It writes `split_file1`, `split_file2`, ... into a `file_split/` folder in the current directory, keeping the input's extension. Warning: if `file_split/` already exists, the script deletes it and everything in it before writing. Chunks are sliced with `iloc`, so it works on pandas 2.x (the old `DataFrame.append` loop was removed in pandas 2.0), and a final partial chunk is written with the same separator as the full chunks:

```bash
python "Split Files Into Chunks.py" data.csv 100
```

- `String search from multiple files.py` — prompts for a text string and a folder path, then searches the files under that folder (including subfolders) and prints the path of the first file containing the text, or `<text> not found!` if none does. Binary or unreadable files are skipped instead of stopping the search with a decode error:

```bash
python "String search from multiple files.py"
# input text : TODO
# path : C:/Users/you/project
```

- `Organized download folder with different categories.py` — sorts files by extension into category folders (`images`, `videos`, `musics`, `zip`, `documents`, `setup`, `programs`, `design`, and `others` for anything unmatched). Before running it, edit the hardcoded `E:\downloads` path at the top to your own downloads folder, and create a `download-sorting` folder next to it containing those category subfolders — the script moves files into `../download-sorting/<category>` but does not create the folders itself.

## Web, image and system scripts: inputs and outputs

Four more scripts, with exactly what they read and write:

- `Fetch all links from a given webpage.py` — prompts for a link, downloads the page with `requests`, collects the `href` of every `<a>` tag with BeautifulSoup, and appends only the first 10 links to `myLinks.txt` in the current folder (append mode, so repeated runs keep adding lines instead of overwriting). A full `http://` or `https://` address is used as typed; a bare domain gets `https://` prepended:

```bash
python "Fetch all links from a given webpage.py"
# Enter Link: example.com
```

- `Capture Screenshots At Regular Intervals of Time.py` — takes screenshots with pyautogui in a loop until you stop it with Ctrl+C, saving each one as `HH_MM_SS.jpg` in the output folder (created if missing). Options: `-p/--path` for the folder (default `./images`), `-t/--type` for the unit (`h` hours or `m` minutes, default `h`) and `-f/--frequency` for how many screenshots per unit (default 1, so one per hour as shipped). The `s` (seconds) unit mentioned in the help text is not actually handled in the code — it falls through to the 1-second minimum interval:

```bash
python "Capture Screenshots At Regular Intervals of Time.py" -t m -f 2
# one screenshot every 30 seconds, saved in ./images
```

- `Image Watermarking.py` — prompts for a folder path and a watermark image path, then watermarks every `.png` and `.jpg` file in that folder (lowercase extensions only) and saves the results under the same filenames in an `output/` subfolder it creates. The watermark is resized to a square 8% of the base image's width and pasted in the bottom-right corner, 20 pixels from each edge, using Pillow:

```bash
python "Image Watermarking.py"
# Enter Folder Path:C:/Users/you/Pictures
# Enter Watermark Path:C:/Users/you/logo.png
```

- `Python script to compress folders and files.py` — pass a file or folder path as the only argument. A folder is zipped recursively (every file under it, including subfolders) into `<folder>.zip` next to it, after printing the list of files it will include; a single file becomes `<file>.zip`. Entries are stored under the paths as walked, so pass a relative folder name if you do not want your local directory path baked into the archive:

```bash
python "Python script to compress folders and files.py" my-folder
# creates my-folder.zip
```

## Utility scripts: inputs and outputs

Four small utility scripts, with exactly what they ask for and print:

- `Calculate Your Age.py` — prompts for your name and your age in years (not your date of birth), then prints that age converted to months and to days, counting leap years with `calendar.isleap`. Because it only knows your age in whole years, the month and day figures are approximate — they are worked out from today's date, not your birthday:

```bash
python "Calculate Your Age.py"
# input your name: Hemant
# input your age: 21
# Hemant's age is 21 years or ... months or ... days
```

- `Decimal to Binary converter.py` — shows a two-option menu: `1` converts a decimal number to binary, `2` converts a binary number back to decimal. Any other menu choice (or a non-numeric entry) prints `please choose a valid option`. Negative numbers keep their sign in both directions (for example `-5` converts to `-101`, and `-101` converts back to `-5`):

```bash
python "Decimal to Binary converter.py"
# Choose an option:
#  1. Decimal to binary
#  2. Binary to decimal
# Option: 1
# Input your decimal number:
# Decimal: 13
# Binary: 1101
```

- `Get the IP Address and Hostname of A Website.py` — prompts for a website address and prints the hostname you typed plus the IP address `socket.gethostbyname` resolves it to. Type the bare hostname (for example `example.com`), not a full `https://` URL — an address it cannot resolve prints `Invalid Hostname` with the socket error instead of crashing:

```bash
python "Get the IP Address and Hostname of A Website.py"
# Please enter website address(URL):example.com
# Hostname: example.com
# IP: <the resolved IP address>
```

- `Low Battery Notification.py` — watches the laptop battery with `psutil` and shows a desktop notification (via `plyer`, falling back to the console) when the charge drops to or below the threshold while the charger is unplugged. It alerts once per drop, and only again after the charger is plugged in or the charge rises above the threshold. Options: `--threshold` for the alert percent (default 20), `--interval` for seconds between checks (default 60) and `--once` to check a single time and exit. Stop the watcher with Ctrl+C:

```bash
python "Low Battery Notification.py" --once
# Battery: 82% | Charging

python "Low Battery Notification.py" --threshold 30 --interval 30
# checks every 30 seconds, alerts at 30% or below while unplugged
```

## Web and communication scripts: inputs and outputs

Four more scripts, with exactly what they ask for and write:

- `Find IMDB Ratings.py` — prompts for the folder holding your film files, treats every file in that folder as a film (using the filename without its extension as the title), searches IMDb for each title with `requests` + BeautifulSoup, and writes the matches to `film_ratings.csv` in the current folder with `Film Name`, `Rating` and `Genre` columns. A title can produce more than one row if several search results contain it, and a film with no matching result is simply left out. It scrapes IMDb's search-page HTML (the `lister-item-content` markup), so it breaks if IMDb changes that page structure:

```bash
python "Find IMDB Ratings.py"
# Enter the path where your films are: C:/Users/you/films
# writes film_ratings.csv
```

- `Scrap and Download all images from the WEB Page.py` — prompts for the path to your ChromeDriver executable and a page URL, loads the page in Chrome through Selenium, collects every `<img src>` on the page, and downloads them into an `output/` folder in the current directory as `1.jpg`, `2.png`, and so on (the extension is guessed from the image URL, defaulting to `.jpg`). Images that fail to download are skipped silently. Two things to know as written: it waits a fixed 60 seconds before downloading, and it passes the driver path with Selenium's old `executable_path` argument, which Selenium 4 removed — use Selenium 3 or update that line. The `output\` path separator also makes it Windows-oriented:

```bash
python "Scrap and Download all images from the WEB Page.py"
# Enter Path : C:/path/to/chromedriver.exe
# Enter URL : https://example.com
# Download Complete!!
```

- `Send Emails in Bulk From CSV File.py` — reads your Gmail address and app password from the first two lines of `credentials.txt`, logs in to `smtp.gmail.com:587` with STARTTLS, and sends one message to each address in `emails.csv` (first space-separated field of each row). The subject (`Welcome to Python`) and body are hardcoded in the script, so edit those two variables before sending anything of your own. The credential lines are stripped of their trailing newlines before login:

```bash
python "Send Emails in Bulk From CSV File.py"
# login
# Send To someone@example.com
# sent
```

- `Text To Speech.py` — reads `hello.txt` from the current folder, converts the whole file to English speech with gTTS at normal speed, saves it as `voice.mp3`, and then tries to open/play that file with `os.system("voice.mp3")`, which relies on your operating system having a default player for `.mp3` files. It needs an internet connection, since gTTS calls Google's speech service:

```bash
python "Text To Speech.py"
# reads hello.txt, writes voice.mp3
```

## More scripts: inputs and outputs

Four more scripts, with exactly what they ask for and print:

- `Currency Converter.py` — fetches the latest rates from fixer.io as soon as it starts (before it asks anything), then prompts for one conversion as `<amount> <from> <to>`, for example `100 USD INR`. Type `SHOW` (uppercase) to print the built-in list of currency codes and be prompted again, or `Q` to quit. The amount must be a whole number — the script runs it through `int()` — while the currency codes are uppercased for you, so `100 usd inr` works. It prints the converted amount rounded to two decimals and then exits; run it again for another conversion. An unknown currency code prints `You seem to have inputted wrongly, retry!` and prompts once more. Set the `FIXER_API_KEY` environment variable to your own fixer.io key before running it — the script exits with a message naming the variable when it is not set:

```bash
python "Currency Converter.py"
# Please specify the amount of currency to convert, from currency, to currency (with space in between).
# 100 USD INR
# 100.0 of currency USD amounts to <converted amount> of currency INR today
```

- `Create a simple stopwatch.py` — opens a small Tkinter window titled `Stopwatch` showing `Ready!`, with `Start`, `Stop` and `Reset` buttons (`Stop` and `Reset` start out disabled). `Start` begins counting up once per second in `HH:MM:SS` format and disables itself while running; `Stop` freezes the display; `Reset` puts the counter back to `00:00:00`, whether the stopwatch is running or stopped. The hours keep counting past 24 (for example `25:00:00`) instead of wrapping back to `00:00:00`. There is no lap or split feature, and the resolution is one second. It needs a display and Tkinter available:

```bash
python "Create a simple stopwatch.py"
# opens the Stopwatch window; click Start
```

- `Web Scrapping Youtube Comment.py` — opens one hardcoded YouTube video in Chrome through Selenium, scrolls down, waits a fixed 5 seconds for comments to load, scrolls further, then collects each comment's author and text and writes them to a CSV file with `Author` and `Comment` columns. As written, three things are hardcoded to the author's machine and must be edited before it will run elsewhere: the ChromeDriver path (`C:/Users/hp/Anaconda3/chromedriver.exe`), the video URL, and the output path (`C:/Users/hp/Desktop/commentlist.csv`). It also uses Selenium's old `find_elements_by_xpath`, which Selenium 4 removed, so use Selenium 3 or update those two lines. Only the comments loaded by the two scrolls are collected:

```bash
python "Web Scrapping Youtube Comment.py"
# writes commentlist.csv with Author,Comment columns
```

- `Wifi Password Ejector.py` — Windows only, no input needed. It lists the Wi-Fi profiles saved on the machine with `netsh wlan show profiles`, asks `netsh` for each profile's key in clear text, and prints one line per network: the profile name padded to 30 characters, a `|`, and its saved password (blank if the profile has no key, for example an open network). It only reads profiles already saved on your own machine, and it will not work on macOS or Linux:

```bash
python "Wifi Password Ejector.py"
# <profile name>                |  <saved password>
```

## Notes

A few scripts need something set up first:

- `Wifi Password Ejector.py` — Windows only. It reads saved Wi-Fi profiles with `netsh wlan show profiles`, so it will not work on macOS or Linux.
- `Send Emails in Bulk From CSV File.py` — put a `credentials.txt` next to the script (your Gmail address on the first line, an app password on the second) and an `emails.csv` with the recipient addresses. It sends through Gmail's SMTP server (`smtp.gmail.com`, port 587).
- `Snapshot of The Given Website.py` — pass the URL on the command line and it saves a full-page screenshot as `screenshot.png` in the current folder. It uses headless Chrome through Selenium, so Chrome and `chromedriver-binary` (in `requirements.txt`) are needed:

```bash
python "Snapshot of The Given Website.py" https://example.com
```

- `Currency Converter.py` — fetches live rates from fixer.io. It reads the API key from the `FIXER_API_KEY` environment variable, so set that to your own fixer.io key before running it; no key is stored in the file.
- `Text To Speech.py` — reads `hello.txt` from the same folder, converts it to speech with gTTS and saves `voice.mp3`. It needs an internet connection.
- `Create a simple stopwatch.py` — a Tkinter GUI app, so it needs a display and Tkinter available.

## Troubleshooting

- `ModuleNotFoundError: No module named '...'` — a script needs a library that isn't installed. Install everything with `pip install -r requirements.txt`, or just the one library named in the error (each script lists its imports at the top of the file).
- `Send Emails in Bulk From CSV File.py` fails to log in — Gmail rejects a normal account password for SMTP login. Use an app password (Google account → 2-Step Verification → App passwords) as the second line of `credentials.txt`.
- `Currency Converter.py` exits saying to set `FIXER_API_KEY`, or returns an error or empty rates — set `FIXER_API_KEY` to your own key from fixer.io before running it.
- `Snapshot of The Given Website.py` fails to start Chrome — it uses headless Chrome through Selenium, so Chrome must be installed and `chromedriver-binary` (in `requirements.txt`) must match your Chrome version; a version mismatch is the usual cause.
- `Web Scrapping Youtube Comment.py` fails on startup — it hardcodes the ChromeDriver path `C:/Users/hp/Anaconda3/chromedriver.exe` and the output path `C:/Users/hp/Desktop/commentlist.csv`. Point both at locations on your own machine before running it.
- `Create a simple stopwatch.py` won't open — it's a Tkinter GUI, so it needs a display. It won't run on a headless server or over plain SSH without X forwarding.
- `Wifi Password Ejector.py` errors on macOS or Linux — it shells out to Windows `netsh wlan show profiles`, so it only works on Windows.
- `Low Battery Notification.py` prints "No battery detected on this machine." — the machine (for example a desktop) has no battery for `psutil` to read. Nothing is wrong with the script.
- `Text To Speech.py` fails with `FileNotFoundError` — it reads `hello.txt` from the same folder. Create that file with the text you want spoken, then run it again (it also needs internet for gTTS).

## Project structure

```
Python-Automation-Suite/
├── README.md                  # This file
├── requirements.txt           # Third-party libraries the scripts use
├── CLI Todo App.py
├── Calculate Your Age.py
├── Capture Screenshots At Regular Intervals of Time.py
├── Convert JSON to CSV.py
├── Create a simple stopwatch.py
├── Currency Converter.py
├── Decimal to Binary converter.py
├── Encrypt and Decrypt Texts.py
├── Fetch all links from a given webpage.py
├── Find IMDB Ratings.py
├── Get the IP Address and Hostname of A Website.py
├── Image Watermarking.py
├── Low Battery Notification.py
├── Organized download folder with different categories.py
├── Password Generator.py
├── Python script to compress folders and files.py
├── Scrap and Download all images from the WEB Page.py
├── Send Emails in Bulk From CSV File.py
├── Snapshot of The Given Website.py
├── Split Files Into Chunks.py
├── String search from multiple files.py
├── Terminal Progress Bar.py
├── Text To Speech.py
├── Web Scrapping Youtube Comment.py
└── Wifi Password Ejector.py
```
