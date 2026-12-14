# Energy Generation Analytics — GitHub Pages

This is a static HTML/JavaScript dashboard. It does not require Python or Streamlit when hosted. Plotly.js and PapaParse are loaded from public CDNs; the two CSV files are loaded from the repository's `data/` folder.

## Publish with GitHub Pages

1. Create a GitHub repository, for example `energy-generation-analytics`.
2. Upload the contents of this folder to the repository root. The structure must be:

   ```text
   index.html
   README.md
   data/
     generation_imputed.csv
     wind_imputed.csv
   ```

3. On GitHub, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select branch **main** and folder **/(root)**, then click **Save**.
6. Wait for the Pages deployment to finish. Your site will be available at:

   `https://YOUR-GITHUB-USERNAME.github.io/energy-generation-analytics/`

   Replace `YOUR-GITHUB-USERNAME` and the repository name as appropriate.

## Important privacy note

GitHub Pages is public hosting. If the CSV files contain confidential, licensed, personal, or otherwise restricted data, do not commit them to a public repository. A private repository does not make a GitHub Pages website a private data application; use a suitable authenticated hosting service for restricted data.

## Data and time handling

The source CSV timestamps are parsed as UTC for consistent browser handling, but are displayed as source timestamps. They do not contain timezone offsets. DST identification is based on the last Sunday in March and the 01:00–01:45 source-time interval. Confirm the source timezone convention before treating this as a definitive timezone conversion.
