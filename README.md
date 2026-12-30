# Lee's Resale Deal Finder: automatic feed edition

## What it does
- Keeps the existing local deal calculator, stock and sales tracker.
- Reads a `deals.json` feed generated from public RSS sources.
- GitHub Actions can refresh it on a schedule, even when your device is off.
- **Does not verify actual resale prices or calculate automatic profit**. All feed items are research candidates.

## Setup (one-time)
1. Create a GitHub repository and upload the **contents** of this folder, including `.github/workflows/update-deals.yml`.
2. In repository **Settings > Pages**, publish from the `main` branch, root folder. Your app will be available at the Pages URL.
3. In **Settings > Secrets and variables > Actions > Variables**, create `DEAL_FEEDS` containing comma-separated **HTTPS RSS feed URLs** from sources that permit this use. Find feed URLs in the publishers' official RSS pages. No feeds are preconfigured, so the initial feed is empty.
4. Under **Actions**, run **Update resale deal feed** manually once. Confirm that `deals.json` updates. The schedule then runs around every two days at 08:15 UTC (the `*/2` day-of-month pattern resets at month boundaries and GitHub may delay scheduled runs).
5. Open the published app and press **Refresh deal feed**. You can bookmark it or add the website to your phone's home screen.

## Important limitations
- Requires your own GitHub account, public RSS feed URLs and GitHub Pages configuration. No deployment or scheduler has been activated on your behalf.
- RSS prices are extracted from titles and may be wrong or unavailable. Check the retailer page before buying.
- RSS links are announcements, not necessarily direct retailer checkout links.
- Real sold prices, platform fees and stock levels are **not** automatically verified. A future integration could use authorised marketplace APIs where sold-price data is available.
- Browser-local records may differ across devices. Use Backup JSON to transfer data.
- Scheduled GitHub workflows can be disabled for inactivity. Check the Actions history periodically.
- If your Pages deployment uses a subpath, keep `index.html` and `deals.json` in the same directory.

## eBay comparison feature
- The app now opens an eBay UK sold-listings search for a product and has a comparison calculator with locally saved results.
- Enter sold prices yourself after checking exact model, size and condition. eBay Product Research provides more reliable actual accepted Best Offer prices.
- **Automatic sold-price retrieval is NOT enabled:** eBay Marketplace Insights API is limited release and not open to new applicants. See https://developer.ebay.com/api-docs/buy/ref-buy-browse-filters.html and https://ocsnext.ebay.co.uk/help/selling/selling-tools/product-research?id=4853 .
- Saved comparisons are browser-local, separate from the deal tracker.
