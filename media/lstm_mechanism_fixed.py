from manim import *

class LSTMMechanism(Scene):
    """A clean, staged explanation of one LSTM time step."""

    def construct(self):
        self.camera.background_color = "#101522"

        # Opening title: it is deliberately removed before the technical scenes.
        title = Text("How an LSTM Cell Works", font_size=42, weight=BOLD)
        subtitle = Text(
            "Memory, gates, and the hidden state",
            font_size=24,
            color=GREY_B,
        )
        title.move_to(UP * 0.35)
        subtitle.next_to(title, DOWN, buff=0.22)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.15))
        self.wait(1.2)
        self.play(FadeOut(title), FadeOut(subtitle))

        self.show_inputs_and_gates()
        self.show_cell_update()
        self.show_hidden_state()
        self.show_summary()

    def show_inputs_and_gates(self):
        heading = Text("Inputs and gates", font_size=34, weight=BOLD).to_edge(UP, buff=0.35)
        self.play(Write(heading))

        # Inputs on the left
        x = self.box("Current input", r"x_t", BLUE_C, LEFT * 4.8 + UP * 1.25, 2.5)
        h = self.box("Previous hidden state", r"h_{t-1}", TEAL_C, LEFT * 4.8, 2.5)
        c = self.box("Previous cell state", r"c_{t-1}", PURPLE_C, LEFT * 4.8 + DOWN * 1.25, 2.5)

        joined = self.box(
            "Gate input",
            r"[h_{t-1},\,x_t]",
            GREY_B,
            LEFT * 1.0,
            2.9,
        )
        arrows = VGroup(
            Arrow(x.get_right(), joined.get_left() + UP * 0.25, buff=0.1, color=BLUE_C),
            Arrow(h.get_right(), joined.get_left(), buff=0.1, color=TEAL_C),
        )
        self.play(FadeIn(x), FadeIn(h), FadeIn(c))
        self.play(FadeIn(joined), *[GrowArrow(a) for a in arrows])
        self.wait(0.5)

        # Gates are displayed in a vertical column; no equations compete for this space.
        gate_data = [
            ("Forget gate", r"f_t", RED_C, 1.35, "Controls what old memory is retained"),
            ("Input gate", r"i_t", GREEN_C, 0.35, "Controls how much new content is written"),
            ("Candidate", r"\tilde{c}_t", YELLOW_C, -0.65, "Proposes candidate memory content"),
            ("Output gate", r"o_t", BLUE_C, -1.65, "Controls what becomes visible in h_t"),
        ]
        gates = VGroup()
        gate_arrows = VGroup()
        for label, formula, color, y, _ in gate_data:
            g = self.box(label, formula, color, RIGHT * 2.65 + UP * y, 2.35)
            gates.add(g)
            gate_arrows.add(
                Arrow(joined.get_right(), g.get_left(), buff=0.08, color=color, stroke_width=2)
            )
        self.play(
            LaggedStart(*[FadeIn(g) for g in gates], lag_ratio=0.12),
            LaggedStart(*[GrowArrow(a) for a in gate_arrows], lag_ratio=0.12),
            run_time=2.2,
        )
        self.wait(0.7)

        # Clear diagram, then show equations in a readable full-width layout.
        self.play(*[FadeOut(m) for m in [heading, x, h, c, joined, arrows, gates, gate_arrows]])
        eq_heading = Text("Gate computations", font_size=34, weight=BOLD).to_edge(UP, buff=0.4)
        eqs = VGroup(
            MathTex(r"f_t=\sigma(W_f[h_{t-1},x_t]+b_f)", font_size=34),
            MathTex(r"i_t=\sigma(W_i[h_{t-1},x_t]+b_i)", font_size=34),
            MathTex(r"\tilde{c}_t=\tanh(W_c[h_{t-1},x_t]+b_c)", font_size=34),
            MathTex(r"o_t=\sigma(W_o[h_{t-1},x_t]+b_o)", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        eqs.move_to(DOWN * 0.15)
        note = Text(
            "The gates are learned functions of the current input and previous hidden state.",
            font_size=20,
            color=GREY_B,
        ).to_edge(DOWN, buff=0.45)
        self.play(Write(eq_heading), LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.18))
        self.play(FadeIn(note))
        self.wait(2)
        self.play(*[FadeOut(m) for m in [eq_heading, eqs, note]])

    def show_cell_update(self):
        heading = Text("1. Update the cell state", font_size=34, weight=BOLD).to_edge(UP, buff=0.35)
        sub = Text("The cell state is the LSTM's memory pathway", font_size=21, color=GREY_B)
        sub.next_to(heading, DOWN, buff=0.12)
        self.play(Write(heading), FadeIn(sub))

        # Two independent paths: retained old memory and gated candidate content.
        old = self.box("Previous memory", r"c_{t-1}", PURPLE_C, LEFT * 4.8 + UP * 0.85, 2.55)
        forget = self.box("Forget gate", r"f_t", RED_C, LEFT * 1.65 + UP * 0.85, 2.2)
        mult_old = MathTex(r"\odot", font_size=48).move_to(RIGHT * 0.0 + UP * 0.85)
        kept = self.box("Retained memory", r"f_t\odot c_{t-1}", RED_C, RIGHT * 3.2 + UP * 0.85, 3.0)

        inp = self.box("Input gate", r"i_t", GREEN_C, LEFT * 4.8 + DOWN * 0.85, 2.2)
        cand = self.box("Candidate content", r"\tilde{c}_t", YELLOW_C, LEFT * 1.65 + DOWN * 0.85, 2.55)
        mult_new = MathTex(r"\odot", font_size=48).move_to(RIGHT * 0.0 + DOWN * 0.85)
        added = self.box("New information", r"i_t\odot\tilde{c}_t", GREEN_C, RIGHT * 3.2 + DOWN * 0.85, 3.0)

        self.play(
            LaggedStart(
                *[FadeIn(m) for m in [old, forget, mult_old, kept, inp, cand, mult_new, added]],
                lag_ratio=0.1,
            ),
            run_time=2.4,
        )
        eq = MathTex(
            r"c_t=f_t\odot c_{t-1}+i_t\odot\tilde{c}_t",
            font_size=40,
        ).to_edge(DOWN, buff=0.45)
        self.play(Write(eq))
        self.play(
            Indicate(VGroup(old, forget, mult_old, kept), color=RED_C),
            Indicate(VGroup(inp, cand, mult_new, added), color=GREEN_C),
        )
        self.wait(2)
        self.play(*[FadeOut(m) for m in [heading, sub, old, forget, mult_old, kept, inp, cand, mult_new, added, eq]])

    def show_hidden_state(self):
        heading = Text("2. Produce the hidden state", font_size=34, weight=BOLD).to_edge(UP, buff=0.4)
        sub = Text("The output gate controls which part of the memory is exposed", font_size=21, color=GREY_B)
        sub.next_to(heading, DOWN, buff=0.12)
        self.play(Write(heading), FadeIn(sub))

        cell = self.box("Updated cell state", r"c_t", PURPLE_C, LEFT * 4.7 + UP * 0.35, 2.65)
        tanh = self.box("Memory signal", r"\tanh(c_t)", YELLOW_C, LEFT * 1.35 + UP * 0.35, 2.65)
        gate = self.box("Output gate", r"o_t", BLUE_C, LEFT * 1.35 + DOWN * 1.15, 2.2)
        mult = MathTex(r"\odot", font_size=48).move_to(RIGHT * 2.05 + DOWN * 0.05)
        hidden = self.box("New hidden state", r"h_t", TEAL_C, RIGHT * 4.55 + DOWN * 0.05, 2.55)

        arrows = VGroup(
            Arrow(cell.get_right(), tanh.get_left(), buff=0.1, color=YELLOW_C),
            Arrow(tanh.get_right(), mult.get_left(), buff=0.1, color=YELLOW_C),
            Arrow(gate.get_right(), mult.get_bottom(), buff=0.1, color=BLUE_C),
            Arrow(mult.get_right(), hidden.get_left(), buff=0.1, color=TEAL_C),
        )
        eq = MathTex(r"h_t=o_t\odot\tanh(c_t)", font_size=42).to_edge(DOWN, buff=0.5)
        self.play(
            FadeIn(cell), FadeIn(tanh), FadeIn(gate), FadeIn(mult), FadeIn(hidden),
            *[GrowArrow(a) for a in arrows],
            run_time=2.3,
        )
        self.play(Write(eq))
        self.wait(2)
        self.play(*[FadeOut(m) for m in [heading, sub, cell, tanh, gate, mult, hidden, arrows, eq]])

    def show_summary(self):
        heading = Text("LSTM: the complete update", font_size=38, weight=BOLD).to_edge(UP, buff=0.55)
        eq1 = MathTex(
            r"c_t=f_t\odot c_{t-1}+i_t\odot\tilde{c}_t",
            font_size=43,
        ).move_to(UP * 0.65)
        eq2 = MathTex(
            r"h_t=o_t\odot\tanh(c_t)",
            font_size=43,
        ).move_to(DOWN * 0.65)
        labels = VGroup(
            Text("Cell state: carries information forward through time", font_size=22, color=PURPLE_C),
            Text("Hidden state: exposes the current representation to the next layer / step", font_size=22, color=TEAL_C),
        ).arrange(DOWN, buff=0.35).to_edge(DOWN, buff=0.55)
        self.play(Write(heading), Write(eq1), Write(eq2), FadeIn(labels))
        self.wait(3)

    @staticmethod
    def box(label, formula, color, position, width=2.65):
        rect = RoundedRectangle(
            corner_radius=0.15,
            width=width,
            height=0.95,
            stroke_color=color,
            stroke_width=2.2,
            fill_color=color,
            fill_opacity=0.13,
        ).move_to(position)
        caption = Text(label, font_size=15, color=GREY_B).next_to(rect, UP, buff=0.05)
        math = MathTex(formula, font_size=32, color=color).move_to(rect.get_center())
        return VGroup(rect, caption, math)
