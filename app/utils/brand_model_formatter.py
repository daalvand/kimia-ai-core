class BrandModelRenderer:
    @staticmethod
    def render_brand_model(brand):
        info = brand.get("brand_information", {})
        return " ".join(
            BrandModelRenderer._render_overview(info.get("brand_overview", {}))
            + BrandModelRenderer._render_visual_design(info.get("visual_design", {}))
            + BrandModelRenderer._render_values(info.get("brand_values", {}))
            + BrandModelRenderer._render_voice(brand.get("brand_voice", {}))
            + BrandModelRenderer._render_audience(brand.get("target_audience", {}))
        )

    @staticmethod
    def _render_overview(bo):
        parts = []
        if name := bo.get("name"):
            parts.append(f"Our brand is called {name}.")
        if bio := bo.get("bio"):
            parts.append(f"It is described as {bio}.")
        if tag := bo.get("tagline"):
            parts.append(f"Its tagline is '{tag}'.")
        if bm := bo.get("business_model"):
            parts.append(f"We operate under the following business model: {bm}.")
        return parts

    @staticmethod
    def _render_visual_design(vd):
        parts = []
        if cols := vd.get("colors"):
            parts.append(f"Our color palette includes {', '.join(cols)}.")
        if typo := vd.get("typography"):
            parts.append(f"We use {typo} typography.")
        return parts

    @staticmethod
    def _render_values(bv):
        parts = []
        if v := bv.get("vision"):
            parts.append(f"Our vision is {v}.")
        if m := bv.get("mission"):
            parts.append(f"Our mission is {m}.")
        if cvs := bv.get("core_values"):
            parts.append(f"We stand by these core values: {', '.join(cvs)}.")
        return parts

    @staticmethod
    def _render_voice(bv):
        parts = []
        if ch := bv.get("characteristics"):
            parts.append(f"The brand voice is characterized by {', '.join(ch)}.")
        if ws := bv.get("writing_style"):
            parts.append(f"Our writing style features {', '.join(ws)}.")
        if tv := bv.get("tone_of_voice"):
            parts.append(f"The tone we use is {', '.join(tv)}.")
        if pov := bv.get("point_of_view"):
            parts.append(f"We write from the {pov} point of view.")
        if ln := bv.get("length"):
            parts.append(f"Preferred post length is {ln}.")
        if vl := bv.get("vocabulary_level"):
            parts.append(f"Vocabulary level is {vl}.")
        return parts

    @staticmethod
    def _render_audience(ta):
        parts = []
        demos = ta.get("demographics", {})
        if ar := demos.get("age_range"):
            parts.append(f"Our audience is aged {', '.join(ar)}.")
        if g := demos.get("gender"):
            parts.append(f"They identify as {', '.join(g)}.")
        return parts
