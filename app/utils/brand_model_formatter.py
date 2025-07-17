class BrandModelRenderer:
    @staticmethod
    def render_brand_model(brand):
        info = brand.get("brand_information") or {}
        return " ".join(
            BrandModelRenderer._render_overview(info.get("brand_overview") or {})
            + BrandModelRenderer._render_visual_design(info.get("visual_design") or {})
            + BrandModelRenderer._render_values(info.get("brand_values") or {})
            + BrandModelRenderer._render_voice(brand.get("brand_voice") or {})
            + BrandModelRenderer._render_audience(brand.get("target_audience") or {})
        )

    @staticmethod
    def _render_overview(brand_overview):
        parts = []
        if name := brand_overview.get("name"):
            parts.append(f"Our brand is called {name}.")
        if bio := brand_overview.get("bio"):
            parts.append(f"It is described as {bio}.")
        if tag := brand_overview.get("tagline"):
            parts.append(f"Its tagline is '{tag}'.")
        if bm := brand_overview.get("business_model"):
            parts.append(f"We operate under the following business model: {bm}.")
        return parts

    @staticmethod
    def _render_visual_design(visual_design):
        parts = []
        if cols := visual_design.get("colors"):
            parts.append(f"Our color palette includes {', '.join(cols)}.")
        if typo := visual_design.get("typography"):
            parts.append(f"We use {typo} typography.")
        return parts

    @staticmethod
    def _render_values(brand_values):
        parts = []
        if v := brand_values.get("vision"):
            parts.append(f"Our vision is {v}.")
        if m := brand_values.get("mission"):
            parts.append(f"Our mission is {m}.")
        if cvs := brand_values.get("core_values"):
            parts.append(f"We stand by these core values: {', '.join(cvs)}.")
        return parts

    @staticmethod
    def _render_voice(brand_voice):
        parts = []
        if ch := brand_voice.get("characteristics"):
            parts.append(f"The brand voice is characterized by {', '.join(ch)}.")
        if ws := brand_voice.get("writing_style"):
            parts.append(f"Our writing style features {', '.join(ws)}.")
        if tv := brand_voice.get("tone_of_voice"):
            parts.append(f"The tone we use is {', '.join(tv)}.")
        if pov := brand_voice.get("point_of_view"):
            parts.append(f"We write from the {pov} point of view.")
        if ln := brand_voice.get("length"):
            parts.append(f"Preferred post length is {ln}.")
        if vl := brand_voice.get("vocabulary_level"):
            parts.append(f"Vocabulary level is {vl}.")
        return parts

    @staticmethod
    def _render_audience(target_audience):
        parts = []
        demos = target_audience.get("demographics") or {}
        if ar := demos.get("age_range"):
            parts.append(f"Our audience is aged {', '.join(ar)}.")
        if g := demos.get("gender"):
            parts.append(f"They identify as {', '.join(g)}.")
        return parts
