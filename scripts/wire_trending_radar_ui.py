import pathlib

tier_file = pathlib.Path("src/pages/vram/[tier].astro")
tier_txt = tier_file.read_text(encoding="utf-8")

if "TrendingGgufRadar" not in tier_txt:
    tier_txt = tier_txt.replace(
        'import GpuUpgrade from "../../components/GpuUpgrade.astro";',
        'import GpuUpgrade from "../../components/GpuUpgrade.astro";\nimport TrendingGgufRadar from "../../components/TrendingGgufRadar.astro";',
        1,
    )
    anchor = '<a href="/tool/triposr/" class="text-slate-300 hover:text-white underline">TripoSR 6GB 3D Guide</a>\n    </div>\n  </section>'
    if anchor not in tier_txt:
        anchor = 'TripoSR 6GB 3D Guide</a>\n    </div>'
        idx = tier_txt.find(anchor)
        assert idx != -1, "Khong tim thay diem chen trong vram/[tier].astro"
        close_sec = tier_txt.find("</section>", idx)
        assert close_sec != -1
        insert_pos = close_sec + len("</section>")
        tier_txt = (
            tier_txt[:insert_pos]
            + '\n\n  <TrendingGgufRadar maxVramGb={maxVram} heading={`Trending 2026 GGUF Models for ${label}`} limit={6} />'
            + tier_txt[insert_pos:]
        )
    else:
        tier_txt = tier_txt.replace(
            anchor,
            anchor + '\n\n  <TrendingGgufRadar maxVramGb={maxVram} heading={`Trending 2026 GGUF Models for ${label}`} limit={6} />',
            1,
        )
    tier_file.write_text(tier_txt, encoding="utf-8")
    print("Da gan TrendingGgufRadar vao src/pages/vram/[tier].astro")

calc_file = pathlib.Path("src/pages/vram-calculator.astro")
calc_txt = calc_file.read_text(encoding="utf-8")
if "TrendingGgufRadar" not in calc_txt:
    calc_txt = calc_txt.replace(
        'import BaseLayout from "../layouts/BaseLayout.astro";',
        'import BaseLayout from "../layouts/BaseLayout.astro";\nimport TrendingGgufRadar from "../components/TrendingGgufRadar.astro";',
        1,
    )
    calc_anchor = '<section class="grid grid-cols-1 md:grid-cols-2 gap-6">'
    assert calc_anchor in calc_txt, "Khong tim thay diem chen trong vram-calculator.astro"
    calc_txt = calc_txt.replace(
        calc_anchor,
        '<TrendingGgufRadar heading="Trending Hugging Face GGUF Models This Week" limit={8} />\n\n    ' + calc_anchor,
        1,
    )
    calc_file.write_text(calc_txt, encoding="utf-8")
    print("Da gan TrendingGgufRadar vao src/pages/vram-calculator.astro")
