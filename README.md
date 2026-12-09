# People's Welfare Foundation — website

A bilingual (English / বাংলা) website for People's Welfare Foundation, Laksam, Cumilla.
It is a plain static site: no database and no server code, so it can be hosted free on GitHub Pages.

- `docs/` is the finished website. English pages are in `docs/`, Bengali pages in `docs/bn/`.
- `src/content.py` holds **all the text** on the site, in both languages.
- `src/build.py` turns that text into the pages in `docs/`.
- `src/fetch_media.py` copies photos and PDFs from the old website into `docs/media/`.
- `site-workflow.yml` is the GitHub Action that runs all of this for you (see step 4).

---

## Put the site on GitHub (first time)

1. **Create the repository.** On github.com, click **+** (top right) → **New repository**.
   Name it `pwf-website`, choose **Public**, leave the other boxes unticked, and click **Create repository**.

2. **Upload the files.** On the new repository's page, click **uploading an existing file**
   (or **Add file → Upload files**). Unzip the download, open the folder, select
   **`docs`, `src`, `README.md` and `site-workflow.yml`** together, and drag them into the browser.
   Click **Commit changes**.

3. **Turn on GitHub Pages.** Go to **Settings → Pages**. Under **Build and deployment → Source**,
   choose **GitHub Actions**.

4. **Add the build action.** Go back to the **Code** tab and click **Add file → Create new file**.
   In the name box type exactly `.github/workflows/site.yml` (the slashes make the folders).
   Open `site-workflow.yml` from the download, copy everything in it, and paste it into the big box.
   Click **Commit changes**.

5. **Wait about two minutes**, then open the **Actions** tab. When "Build and publish site" shows a
   green tick, the site is live at `https://YOUR-GITHUB-NAME.github.io/pwf-website/`
   (the exact link is also under **Settings → Pages**).

The action also copies every photo and PDF from the old website into the repository
(`docs/media/`), so the new site keeps working after the old one is switched off.

## Moving to peopleswelfarefoundation.org later

When you are happy with the new site:

1. Make sure the action has run at least once (so all photos and PDFs are in `docs/media/`).
2. In the repository, go to **Settings → Pages → Custom domain**, type `peopleswelfarefoundation.org`,
   and click **Save**. Tick **Enforce HTTPS** once it becomes available.
3. Create a file `docs/CNAME` containing just `peopleswelfarefoundation.org` (Add file → Create new file).
4. At the company where the domain is registered, change its DNS records:
   - four **A** records for `@` pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - a **CNAME** record for `www` pointing to `YOUR-GITHUB-NAME.github.io`
   DNS changes can take a few hours to work everywhere.

Old addresses such as `whoWeAre.php` or `annualReports.php` automatically forward to the matching new page.

## Changing text or photos

1. Open `src/content.py` on GitHub and click the pencil icon to edit.
2. Every piece of text appears as `T("English", "বাংলা")`. Change the words inside the quotes.
3. Click **Commit changes**. The action rebuilds the site in about two minutes.

To add donation details, fill in `DONATION` near the top of `src/content.py`, for example
`"mobile_wallet": "bKash (Personal): 01XXXXXXXXX"`.

To add a news item, copy one of the entries under `NEWS → "items"` and change it.
Newest items go first.

## Building on your own computer (optional)

```
pip install pillow
python3 src/build.py         # writes the pages into docs/
python3 src/fetch_media.py   # copies photos/PDFs from the old site
python3 src/build.py         # rebuild so pages use the copied files
```
Open `docs/index.html` in a browser to see the result.

## Please check

- **Bengali text**: translated for this redesign. A native speaker should proofread it, especially
  names of people and places (for example কাইতরা for Kaitra, বড়িগাঁও for Barigawn).
- **"Overdue" figure** on the At a glance page is written as `145,563,91` on the old website,
  which looks like a typing mistake. Correct it in `src/content.py` (search for `Overdue`).
- **Branches**: At a glance says 5 branches, but the Microfinance branch table on the old site lists 4.
- **Donation details** are not on the old site, so the Donate page asks people to call or email.
