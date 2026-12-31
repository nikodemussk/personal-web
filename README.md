# personal-web

Nikodemus "Niko" Kohar's personal site.

## Develop

```bash
npm install
npm run dev
```

The dev server prints a local URL. The production build uses base `/` for `https://nikodemus.dev/`.

## Build

```bash
npm run typecheck
npm run lint
npm run build
npm run preview
```

`npm run layout` regenerates `src/layout/desktopLayout.ts` and `src/layout/phoneLayout.ts` from the option-5 still placement rules.

## Deploy

Pushes to `main` run `.github/workflows/pages.yml` and publish to [https://nikodemus.dev/](https://nikodemus.dev/). `public/CNAME` keeps the custom domain.

If Pages is not enabled yet: open **Settings → Pages**, set **Source** to **GitHub Actions**.
