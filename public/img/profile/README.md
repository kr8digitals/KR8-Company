# Profile & business-profile image set

Pre-cropped, platform-ready images for the KR8 Digitals business profile,
Google Business Profile, social handles and directory listings.

Every file here is derived from existing site or brand assets — no new
photography, no upscaling. Each was cropped to the exact aspect ratio the
platform requires, so nothing gets awkwardly re-cropped on upload.

| File | Size | Ratio | Use it for |
| --- | --- | --- | --- |
| `kr8-logo-1024.png` | 1024×1024 | 1:1 | Primary avatar / profile picture (light ground) |
| `kr8-logo-dark-1024.png` | 1024×1024 | 1:1 | Primary avatar for dark-mode surfaces |
| `kr8-logo-512.png` | 512×512 | 1:1 | Avatar where 1024 is rejected (some directories cap at 512) |
| `kr8-logo-dark-512.png` | 512×512 | 1:1 | Same, dark variant |
| `kr8-founder-1024.jpg` | 1024×1024 | 1:1 | Founder / personal profile picture (Kenneth Timothy Iziogo) |
| `kr8-cover-1500x500.jpg` | 1500×500 | 3:1 | X / Twitter header |
| `kr8-cover-1200x630.jpg` | 1200×630 | 1.91:1 | Open Graph, LinkedIn, Facebook, link previews |
| `kr8-academy-1200x630.jpg` | 1200×630 | 1.91:1 | KR8 Academy / education positioning, "what we do" cards |
| `kr8-team-1200x630.jpg` | 1200×630 | 1.91:1 | Team, training, culture, hiring |
| `kr8-work-afristem-1200x630.jpg` | 1200×630 | 1.91:1 | Client work / portfolio credibility |
| `kr8-brand-identity-1200x630.jpg` | 1200×630 | 1.91:1 | Branding & design capability |
| `kr8-studio-1200x630.jpg` | 1200×630 | 1.91:1 | Studio / office location, about section |
| `kr8-services-web-1200x630.jpg` | 1200×630 | 1.91:1 | Website development capability |
| `kr8-academy-1024-square.jpg` | 1024×1024 | 1:1 | Square gallery crop of the Academy shot |
| `kr8-team-1024-square.jpg` | 1024×1024 | 1:1 | Square gallery crop of the team shot |
| `kr8-studio-1024-square.jpg` | 1024×1024 | 1:1 | Square gallery crop of the studio shot |
| `kr8-brand-1024-square.jpg` | 1024×1024 | 1:1 | Square gallery crop of the brand shot |

## Provenance

| Output | Source asset |
| --- | --- |
| logo set | `public/img/brand/kr8-mark.png` (512×512, transparent) |
| founder | `public/img/team/founder-timfire.jpg` |
| cover (3:1) | `public/img/hero/daylight-studio-arch.webp` |
| cover (1.91:1) | `public/img/hero/daylight-prism-atelier.webp` |
| academy | `public/img/cinema/academy-cohort-cinema-desk.webp` |
| team | `public/img/programs/free-training-academy.webp` |
| client work | `public/img/sites/afristem-full.webp` |
| brand | `public/img/services/brand-identity.webp` |
| studio | `public/img/about/kr8-ecosystem-studio.webp` |
| services | `public/img/cinema/website-engineering-cinema-desk.webp` |

## Regenerating

Crops use a cover-fit with a per-image vertical focus point. To rebuild, run
the generation script from the repo root with Pillow installed:

```bash
python3 scripts/generate-profile-images.py
```

Brand ground colours used for the logo padding: light `#f6f2fb`, dark `#0a0614`.
