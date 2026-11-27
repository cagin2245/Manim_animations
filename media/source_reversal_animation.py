from manim import *

# Render with:
# manim -pqh source_reversal_final.py SourceReversalFinal
#
# The four encoder cells are four time steps of ONE recurrent LSTM,
# not four stacked LSTM layers. The final comparison is schematic:
# it illustrates the shorter temporal gap for the example alignment I -> Je.


class SourceReversalFinal(Scene):
    BLUE = BLUE_C
    GREEN = GREEN_C
    YELLOW_HI = YELLOW

    def token(self, word, color=BLUE_C, width=1.18, height=0.58, font_size=25):
        box = RoundedRectangle(
            corner_radius=0.12,
            width=width,
            height=height,
            stroke_color=color,
            stroke_width=2,
            fill_color=color,
            fill_opacity=0.12,
        )
        label = Text(word, font_size=font_size, weight=MEDIUM)
        if label.width > width - 0.12:
            label.scale_to_fit_width(width - 0.12)
        label.move_to(box)
        return VGroup(box, label)

    def cell(self, x, y, t):
        box = RoundedRectangle(
            corner_radius=0.14,
            width=1.28,
            height=0.82,
            stroke_color=BLUE_B,
            stroke_width=2,
            fill_color=BLUE_E,
            fill_opacity=0.22,
        ).move_to([x, y, 0])
        name = Text("LSTM", font_size=21, color=BLUE_A).move_to(box)
        step = Text(f"t={t}", font_size=17, color=GREY_A)
        step.next_to(box, DOWN, buff=0.10)
        return VGroup(box, name, step)

    def recurrent_arrows(self, cells):
        return VGroup(*[
            Arrow(
                cells[i][0].get_right(), cells[i + 1][0].get_left(),
                buff=0.07, stroke_width=3, color=BLUE_B,
                max_tip_length_to_length_ratio=0.18,
            )
            for i in range(len(cells) - 1)
        ])

    def show_encoder(self, words, highlight_index):
        xs = [-3.9, -1.3, 1.3, 3.9]
        cell_y = 0.42
        tokens = VGroup(*[
            self.token(w, YELLOW if i == highlight_index else BLUE_B)
            .move_to([xs[i], 1.55, 0])
            for i, w in enumerate(words)
        ])
        cells = VGroup(*[self.cell(x, cell_y, i + 1) for i, x in enumerate(xs)])
        inputs = VGroup(*[
            Arrow(tokens[i].get_bottom(), cells[i][0].get_top(),
                  buff=0.06, color=BLUE_B, stroke_width=2.5)
            for i in range(4)
        ])
        recurrent = self.recurrent_arrows(cells)

        for i in range(4):
            self.play(
                FadeIn(tokens[i], shift=UP * 0.10),
                FadeIn(cells[i]),
                GrowArrow(inputs[i]),
                run_time=0.42,
            )
            if i:
                self.play(GrowArrow(recurrent[i - 1]), run_time=0.22)
            if i == highlight_index:
                self.play(
                    Indicate(tokens[i], color=YELLOW, scale_factor=1.10),
                    Indicate(cells[i][0], color=YELLOW, scale_factor=1.07),
                    run_time=0.48,
                )
        return cells

    def show_decoder(self, target_words):
        state = RoundedRectangle(
            corner_radius=0.12, width=1.65, height=0.56,
            stroke_color=YELLOW, fill_color=YELLOW, fill_opacity=0.12,
        ).move_to([0, -1.12, 0])
        state_text = Text("final state", font_size=18, color=YELLOW).move_to(state)
        state_arrow = Arrow([3.9, -0.02, 0], state.get_top(),
                            buff=0.08, color=YELLOW, stroke_width=3)
        decoder_label = Text("DECODER", font_size=20, color=GREEN_B)
        decoder_label.move_to([-5.45, -2.20, 0])
        target = VGroup(*[
            self.token(w, GREEN_B, width=1.35, font_size=24)
            .move_to([-3.9 + i * 2.6, -2.78, 0])
            for i, w in enumerate(target_words)
        ])
        output_arrow = Arrow(state.get_bottom(), target[0].get_top(),
                             buff=0.08, color=YELLOW, stroke_width=3)

        self.play(GrowArrow(state_arrow), FadeIn(state), FadeIn(state_text))
        self.play(FadeIn(decoder_label), GrowArrow(output_arrow))
        for item in target:
            self.play(FadeIn(item, shift=UP * 0.10), run_time=0.34)
        self.wait(0.65)

    def clear_except_title(self, title):
        self.play(*[
            FadeOut(mob) for mob in list(self.mobjects) if mob is not title
        ])

    def timeline_row(self, label, words, y, highlighted_index):
        label_mob = Text(label, font_size=22, color=BLUE_B, weight=BOLD)
        label_mob.move_to([-5.45, y, 0])
        xs = [-3.55, -1.95, -0.35, 1.25, 3.55]
        boxes = VGroup()
        for i, word in enumerate(words):
            if i == 4:
                box = self.token(word, GREEN_B, width=1.35, font_size=24)
            else:
                color = YELLOW if i == highlighted_index else BLUE_B
                box = self.token(word, color, width=1.35, font_size=24)
            box.move_to([xs[i], y, 0])
            boxes.add(box)
        arrows = VGroup(*[
            Arrow(boxes[i].get_right(), boxes[i + 1].get_left(),
                  buff=0.08, color=GREY_B, stroke_width=2,
                  max_tip_length_to_length_ratio=0.18)
            for i in range(4)
        ])
        # Mark encoder/decoder boundary before the final target token.
        boundary = DashedLine(
            [2.25, y - 0.48, 0], [2.25, y + 0.48, 0],
            dash_length=0.07, color=GREY_B, stroke_width=2,
        )
        return VGroup(label_mob, boxes, arrows, boundary)

    def construct(self):
        BG = "#101827"
        self.camera.background_color = BG
        title = Text("SOURCE REVERSAL", font_size=34, weight=BOLD)
        title.to_edge(UP, buff=0.25)
        self.play(FadeIn(title))
        self.wait(0.35)

        # ORIGINAL ORDER
        mode = Text("ORIGINAL", font_size=27, color=BLUE_B)
        mode.next_to(title, DOWN, buff=0.25)
        encoder_label = Text("ENCODER", font_size=20, color=BLUE_B)
        encoder_label.move_to([-5.45, 1.55, 0])
        self.play(FadeIn(mode), FadeIn(encoder_label))
        self.show_encoder(["I", "am", "very", "happy"], highlight_index=0)
        self.show_decoder(["Je", "suis", "très", "heureux"])
        self.clear_except_title(title)

        # REVERSED SOURCE ORDER; TARGET ORDER IS UNCHANGED
        mode2 = Text("REVERSED", font_size=27, color=BLUE_B)
        mode2.next_to(title, DOWN, buff=0.25)
        encoder_label2 = Text("ENCODER", font_size=20, color=BLUE_B)
        encoder_label2.move_to([-5.45, 1.55, 0])
        self.play(FadeIn(mode2), FadeIn(encoder_label2))
        self.show_encoder(["happy", "very", "am", "I"], highlight_index=3)
        self.show_decoder(["Je", "suis", "très", "heureux"])
        self.clear_except_title(title)

        # FINAL COMPARISON: four encoder time steps, then first decoder output.
        heading = Text("FIRST SOURCE WORD  →  FIRST TARGET WORD",
                       font_size=25, color=YELLOW)
        heading.next_to(title, DOWN, buff=0.42)
        original = self.timeline_row(
            "ORIGINAL", ["I", "am", "very", "happy", "Je"],
            y=0.62, highlighted_index=0,
        )
        reversed_row = self.timeline_row(
            "REVERSED", ["happy", "very", "am", "I", "Je"],
            y=-1.15, highlighted_index=3,
        )
        encoder_key = Text("ENCODER", font_size=17, color=BLUE_B)
        encoder_key.move_to([0.0, 1.48, 0])
        decoder_key = Text("DECODER", font_size=17, color=GREEN_B)
        decoder_key.move_to([3.55, 1.48, 0])
        self.play(FadeIn(heading), FadeIn(encoder_key), FadeIn(decoder_key))
        self.play(FadeIn(original), run_time=0.8)
        self.play(FadeIn(reversed_row), run_time=0.8)
        # Emphasize the reduced gap: I is read at t=4 rather than t=1.
        self.play(
            Indicate(original[1][0], color=YELLOW),
            Indicate(original[1][4], color=GREEN),
            Indicate(reversed_row[1][3], color=YELLOW),
            Indicate(reversed_row[1][4], color=GREEN),
            run_time=1.0,
        )
        self.wait(2.0)
