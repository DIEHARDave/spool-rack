# Spool Rack

Your [Spoolman](https://github.com/Donkie/Spoolman) spools by printer and lane, in one static web page. Nothing to install: the page runs in your browser and talks to your Spoolman directly.

Use it online in [Pegboard Online](https://projects.die-hard.net/tools/pegboard/#spools), the online version of Pegboard, next to PrintWarden Lite, Printer Plugins Manager and the HelixScreen Layout Editor, or download `index.html` and serve it from your own network.

## Tabs

- **Rack**: one column per printer, one row per lane, built from each spool's **Location** in Spoolman. Spools without a printer location wait in the **Unassigned** column on the right, with a search box. Drag a spool to another lane, to another printer or back to Unassigned, and Spool Rack sets its Location in Spoolman. Drag a printer's header to change the column order. Spoolman's own location list and dashboard groups add empty lanes.
- **Tidy up**: matches every filament in Spoolman against SpoolmanDB (Spoolman's built-in catalog), the [Open Filament Database](https://github.com/OpenFilamentCollective) and [filamentcolors.xyz](https://filamentcolors.xyz/) swatches, and optionally a 3dfilamentprofiles.com "Export My Spools" JSON. It proposes standard names, hex colors and variants: review, edit, tick and **Apply**. **Back up & apply** downloads every filament first. Duplicates can be merged (spools move to the filament you keep). Swatch data © filamentcolors.xyz, CC BY 4.0.
- **Checkup**: loose ends. Filaments without spools, spools without an NFC tag (Spoolman's `tags` list or the `card_uids` extra field), one tag UID on two spools, low spools, spools without weights, filaments missing vendor, material, color or temperatures. **Download report…** saves it all as JSON.

Spool Rack reads Spoolman once when a tab opens, again after a change, and when you press **Refresh**. Settings has an optional auto refresh for the Rack.

## Lanes

A spool shows in a printer's column when its Location is `<printer> <lane>`, where the lane is `lane`, `T`, `E`, `slot` or `tool` followed by a number: `AD5X-1 lane2`, `Creator 5 T0`, `U1 E3`. [LaneTag](https://github.com/DIEHARDave/lanetag-klipper), PrintWarden's Sync and AFC set Locations this way.

Printers in the shared Workshop printer list (Pegboard's **Printers…**, localStorage `workshop.printers`) are read from the printer itself, as PrintWarden Lite reads them:

- **Name**: the name saved in the list, else Fluidd's, else Mainsail's, else the address. A Location written under any of these names lands in the same column; a column button (**N old names**) rewrites those Locations to the name shown.
- **Lanes**: AFC's lane list when AFC runs, else Moonraker's `lane_data` without what AFC leaves behind once removed. A printer with neither gets one spool holder (Location = the printer's name). Lanes Spoolman still remembers but the printer no longer has are dropped; one stays only while a spool sits in it, marked *not on printer*.
- A printer that can't be reached shows its last read, marked *offline*.

Printers not in the list are built from Spoolman's Locations alone, as before.

## Spoolman address

Enter it on first use, or under **Settings…** (in Pegboard: **Settings…**). It is kept in your browser only, shared with the other Workshop tools on the same site (localStorage `workshop.spoolman`).

Spoolman must allow the page's address. Add it to Spoolman's environment (its `.env` file or docker-compose) and restart Spoolman:

```
SPOOLMAN_CORS_ORIGIN=https://projects.die-hard.net
```

Use your own server's address if you host the page yourself, or `*` for any.

## Over HTTPS

From an `https://` page (such as projects.die-hard.net), only Chrome or Edge 142 or newer can reach an `http://` Spoolman on your network, after you allow **local network access** when the browser asks. Other browsers: save the page and serve it from a plain `http://` web server on your own network.

## History

Spool Rack started as Spoolman Standardize (the Tidy up tab), then became Spoolman Dashboard when the Rack and Checkup tabs were added. The old `#standardize` and `#status` links still open the right tab.

## License

GPL-3.0. Part of [DIEHARDave's Workshop](https://projects.die-hard.net/).
