# Free CAD Block Sites — License-First Inventory (2027-01-01)

Purpose: determine what may legally be re-hosted on cad-lisp.netlify.app vs linked with our own EN/AR descriptions. Khaled's rule: download only from sites that do NOT require sign-in; skip login sites entirely. No bulk files were downloaded; no logins/gates bypassed; polite request rate.

## Summary

| Site | Registration to download | Re-hosting allowed? | Verdict |
|---|---|---|---|
| cad-blocks.net | No ("No registration required") | No — mirroring expressly prohibited | **LINK-ONLY** |
| dwgmodels.com | Registration/Login offered; download route unclear | No — distribution/reproduction/sale strictly prohibited | **LINK-ONLY** (login-adjacent; skip per Khaled rule if download needs account) |
| dwgfree.com | No apparent requirement | No — copying files to other sites prohibited unless expressly permitted | **LINK-ONLY** |
| cadblocksfree.com | Free items: no registration (secondary sources; site Cloudflare-blocked to our fetcher) | Unverified — marketplace of third-party sellers, per-file rights | **UNCLEAR → treat LINK-ONLY** |
| freecadfiles.com | No apparent requirement | No license found; copyright footer; user-uploaded content | **UNCLEAR → treat LINK-ONLY** |
| blocks.draftsperson.net | No ("no registration, no accounts") | No — re-hosting expressly prohibited; link instead | **LINK-ONLY** |
| archweb.com/en/cad-dwg | Yes — Login/Sign Up + subscription model | No — distribution prohibited; scraping prohibited | **LINK-ONLY + SKIPPED-LOGIN** |

**Bottom line: none of the seven grants re-hosting/redistribution rights.** Re-uploading their DWG files to CAD Lisp would breach every site's stated terms (or, where unclear, carry unquantified copyright risk to the site and AdSense account). The lawful model, same as eplisp: original EN/AR directory pages per category/block with attribution and download buttons linking to the source page — plus our own original block packs (already started: Essential Architectural Blocks) which we can host freely. Written permission requests to site owners are the only route to re-hosting; draftsperson.net and cad-blocks.net are the most promising (single-owner libraries, clear contact/license pages).

---

## 1. cad-blocks.net — LINK-ONLY
- Terms: https://cad-blocks.net/about-us.html — "Permission is granted to temporarily download one copy of the materials (information) on cad-blocks.net web site for personal, non-commercial transitory viewing only… you may not: modify or copy the materials; use the materials for any commercial purpose… or transfer the materials to another person or 'mirror' the materials on any other server." Footer: "© 2026 cad-blocks.net. All rights reserved."
- Catalog: collections by category (Furniture, Bathroom, Vegetation, Vehicles, Kitchen…); sitemap 82 URLs (category/collection pages). Format DWG. Homepage: "Free CAD blocks in .dwg for AutoCAD and other CAD software, organised by collections. No registration required."
- Downloads: direct from collection pages, no account. Units not stated on pages checked.

## 2. dwgmodels.com — LINK-ONLY
- Terms: https://dwgmodels.com/terms-conditions.html — "Any kind of distribution, reproduction or sale of our content is strictly prohibited!" and "No information from dwgmodels.com including logos, graphical images and files can't be used or copied on other internet web pages without consent of dwgmodels.com."
- Catalog: "More than 1000 AutoCAD Files" (about page); Free DWG + paid "Buy" section; Registration/Login in header — whether free downloads require an account was not verified (did not register). Per Khaled's rule, treat as skip unless a no-login download is confirmed in a live browser.
- Formats DWG; units not stated.

## 3. dwgfree.com — LINK-ONLY
- Terms: https://dwgfree.com/terms-conditions/ — "No information from this Web site, logos, images, or files can not be copied and used on other Internet sites, unless expressly permitted dwgfree.com." Also prohibits publishing drawings violating copyright; user uploads ("Upload your drawings!").
- Catalog: large WordPress library, 41+ category links on homepage (2D/3D animals, furniture, kitchen, projects, trees, transport…), multilingual. robots.txt disallows *.zip/*.dwg crawling. No registration apparent for downloads. Formats DWG/ZIP.

## 4. cadblocksfree.com — UNCLEAR → LINK-ONLY
- Site returned Cloudflare 403 to our fetcher; terms page could not be read directly — do not bypass. Secondary sources (Scan2CAD, LearnArchitecture) describe: free + premium membership models, free downloads without registration, formats DWG/SKP/RVT/3DS, users upload and sell their own models (marketplace; product pages show "Sold By" sellers). Per-file rights therefore vary by seller; no blanket redistribution license could be verified.
- Action: link-only directory pages; re-check terms in a live browser before any other use.

## 5. freecadfiles.com — UNCLEAR → LINK-ONLY
- No terms/license page found (only About/Contact); footer "Copyright © 2018-2022 FreeCADfiles", operator in Amman, Jordan. Content includes user uploads ("+Upload File") and mixed material (projects, details, blocks, 3D, CNC, Revit). Sitemap 455 entries. No redistribution grant anywhere found → default copyright applies.
- Downloads appear ungated; formats mainly DWG. Link-only.

## 6. blocks.draftsperson.net — LINK-ONLY (clearest terms)
- License: https://blocks.draftsperson.net/license/ — "Every CAD block, symbol and detail on this site is free to download and free to use – in personal, educational and commercial projects alike… Use the blocks with no attribution." BUT: "What you cannot do: Resell the block files themselves… **Re-host the files for download on another website**… Publicly re-hosting the files for download is not [fine] – please link to the relevant page on this site instead."
- Catalog: 3,387 blocks (llms.txt), 30+ categories (architecture, MEP, structural, furniture, vehicles, landscaping, electrical, title blocks…), DWG mostly AutoCAD 2000 format, purged/audited, layer 0, insert at 0,0,0. No registration; ad-funded. Machine-readable catalogue at /llms-full.txt — ideal for building our EN/AR link directory accurately.
- Note: commercial use *inside drawings* is allowed, so Khaled may use these blocks in client work; only re-hosting the files is barred.

## 7. archweb.com/en/cad-dwg — LINK-ONLY + SKIPPED-LOGIN
- Terms: https://www.archweb.com/en/terms-and-conditions/ — limited non-transferable license for "informational, personal, non-commercial use only"; excludes "(a) any resale or commercial use… (b) distribution"; "all automatic content extraction techniques are prohibited, including web scraping, robots, crawlers"; subscription/account model with Login/Sign Up.
- Per Khaled's no-sign-in rule: **skipped entirely** for downloading. Directory linking also discouraged by anti-scraping clause; at most a single outbound link to their category page with our own words.

## Recommendation
1. Build "Blocks Library / مكتبة البلوكات" directory on CAD Lisp: category pages EN/AR with our own descriptions, source attribution, and download buttons linking to source pages (draftsperson llms-full.txt + cad-blocks collections give clean structure). No third-party DWG files hosted.
2. Grow our own original block packs (hostable, ZIP, EN/AR) — the asset we actually own.
3. Optionally email draftsperson.net / cad-blocks.net requesting written re-hosting permission with attribution; only re-host if granted in writing.
