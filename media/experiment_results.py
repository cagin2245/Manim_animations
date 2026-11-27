
from manim import *

# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30

BG = "#101827"
WHITE = "#F4F5F7"
GRAY = "#AAB4C3"

BLUE = "#56B4E9"
GREEN = "#65C99A"
RED = "#EF7777"
YELLOW = "#F2C96D"
PURPLE = "#B58AE8"


class ExperimentResults(Scene):

    def construct(self):

        self.camera.background_color = BG

        # -------------------------------------------------
        # HELPERS
        # -------------------------------------------------

        def make_title(main, subtitle):

            title = Text(
                main,
                font="Arial",
                font_size=39,
                weight=BOLD,
                color=WHITE,
            ).move_to(UP * 3.35)

            sub = Text(
                subtitle,
                font="Arial",
                font_size=20,
                color=GRAY,
            ).next_to(title, DOWN, buff=0.15)

            return VGroup(title, sub)

        def make_card(title, original, reversed_, difference, color):

            box = RoundedRectangle(
                width=5.45,
                height=1.75,
                corner_radius=0.15,
                stroke_color=color,
                stroke_width=2,
                fill_color=color,
                fill_opacity=0.06,
            )

            heading = Text(
                title,
                font="Arial",
                font_size=22,
                weight=BOLD,
                color=color,
            )

            values = VGroup(
                Text(
                    f"Original: {original}",
                    font="Arial",
                    font_size=19,
                    color=WHITE,
                ),
                Text(
                    f"Reversed: {reversed_}",
                    font="Arial",
                    font_size=19,
                    color=WHITE,
                ),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)

            delta = Text(
                difference,
                font="Arial",
                font_size=18,
                weight=BOLD,
                color=GREEN,
            )

            content = VGroup(
                heading,
                values,
                delta,
            ).arrange(
                DOWN,
                aligned_edge=LEFT,
                buff=0.17,
            )

            content.scale_to_fit_width(5.0)
            content.move_to(box.get_center())

            return VGroup(box, content)

        def make_curve(axes, xs, ys, color, dashed=False):

            points = [
                axes.c2p(x, y)
                for x, y in zip(xs, ys)
            ]

            curve = VMobject(
                stroke_color=color,
                stroke_width=3,
            )

            curve.set_points_as_corners(points)

            if dashed:
                curve = DashedVMobject(
                    curve,
                    num_dashes=35,
                )

            dots = VGroup(
                *[
                    Dot(point, radius=0.055, color=color)
                    for point in points
                ]
            )

            return VGroup(curve, dots)

        # -------------------------------------------------
        # EXPERIMENT 1 DATA
        # -------------------------------------------------

        epochs = [1, 2, 3, 4, 5, 6]

        original_train = [
            4.6176, 3.7671, 3.4311,
            3.2017, 3.0239, 2.8808,
        ]

        original_val = [
            4.1769, 3.9927, 3.9516,
            3.9697, 4.0013, 4.0471,
        ]

        reversed_train = [
            4.5755, 3.7208, 3.3797,
            3.1471, 2.9697, 2.8273,
        ]

        reversed_val = [
            4.1475, 3.9595, 3.9154,
            3.9339, 3.9742, 4.0209,
        ]

        # -------------------------------------------------
        # SLIDE 1: TRAINING DYNAMICS
        # -------------------------------------------------

        slide1_title = make_title(
            "Training Dynamics",
            "Experiment 1 | Original vs. Reversed Source Order",
        )

        self.play(
            FadeIn(slide1_title),
            run_time=1,
        )

        axes = Axes(
            x_range=[1, 6, 1],
            y_range=[2.5, 5.0, 0.5],
            x_length=10.5,
            y_length=4.25,
            axis_config={
                "color": GRAY,
                "include_numbers": True,
                "font_size": 19,
            },
            tips=False,
        )

        axes.move_to(DOWN * 0.1)

        x_label = Text(
            "Epoch",
            font="Arial",
            font_size=18,
            color=GRAY,
        ).next_to(axes, DOWN, buff=0.18)

        y_label = Text(
            "Cross-Entropy Loss",
            font="Arial",
            font_size=18,
            color=GRAY,
        ).rotate(PI / 2).next_to(
            axes,
            LEFT,
            buff=0.35,
        )

        self.play(
            Create(axes),
            FadeIn(x_label),
            FadeIn(y_label),
            run_time=1.2,
        )

        # Four curves
        original_train_curve = make_curve(
            axes, epochs, original_train, BLUE
        )

        original_val_curve = make_curve(
            axes, epochs, original_val, BLUE, dashed=True
        )

        reversed_train_curve = make_curve(
            axes, epochs, reversed_train, GREEN
        )

        reversed_val_curve = make_curve(
            axes, epochs, reversed_val, GREEN, dashed=True
        )

        self.play(
            Create(original_train_curve),
            run_time=1.5,
        )

        self.play(
            Create(reversed_train_curve),
            run_time=1.5,
        )

        self.play(
            Create(original_val_curve),
            run_time=1.5,
        )

        self.play(
            Create(reversed_val_curve),
            run_time=1.5,
        )

       
        # -------------------------------------------------
        # LEGEND: FOUR EXPLICITLY NAMED SERIES
        # -------------------------------------------------

        def legend_item(label, color, dashed=False):

            if dashed:
                line = DashedLine(
                    LEFT * 0.25,
                    RIGHT * 0.25,
                    color=color,
                    stroke_width=3,
                )
            else:
                line = Line(
                    LEFT * 0.25,
                    RIGHT * 0.25,
                    color=color,
                    stroke_width=3,
                )

            text = Text(
                label,
                font="Arial",
                font_size=16,
                color=WHITE,
            )

            return VGroup(line, text).arrange(
                RIGHT,
                buff=0.12,
            )

        original_train_legend = legend_item(
            "Original — Train",
            BLUE,
            dashed=False,
        )

        original_val_legend = legend_item(
            "Original — Validation",
            BLUE,
            dashed=True,
        )

        reversed_train_legend = legend_item(
            "Reversed — Train",
            GREEN,
            dashed=False,
        )

        reversed_val_legend = legend_item(
            "Reversed — Validation",
            GREEN,
            dashed=True,
        )

        legend_row_1 = VGroup(
            original_train_legend,
            original_val_legend,
        ).arrange(RIGHT, buff=0.8)

        legend_row_2 = VGroup(
            reversed_train_legend,
            reversed_val_legend,
        ).arrange(RIGHT, buff=0.8)

        legend = VGroup(
            legend_row_1,
            legend_row_2,
        ).arrange(DOWN, buff=0.18)

        legend.move_to(DOWN * 3.25)

        self.play(
            FadeIn(legend),
            run_time=0.8,
        )


        # Best validation epoch marker
        best_epoch_dot = Dot(
            axes.c2p(3, 3.9516),
            color=YELLOW,
            radius=0.11,
        )

        best_label = Text(
            "Best validation: Epoch 3",
            font="Arial",
            font_size=17,
            color=YELLOW,
            weight=BOLD,
        ).move_to(RIGHT * 3.5 + UP * 2.25)

        self.play(
            FadeIn(best_epoch_dot),
            FadeIn(best_label),
        )

        self.wait(2)

        slide1 = VGroup(
            slide1_title,
            axes,
            x_label,
            y_label,
            original_train_curve,
            original_val_curve,
            reversed_train_curve,
            reversed_val_curve,
            legend,
            best_epoch_dot,
            best_label,
        )

        self.play(
            FadeOut(slide1),
            run_time=0.8,
        )

       
    

        # -------------------------------------------------
        # SLIDE 2: TEST PERFORMANCE
        # -------------------------------------------------

        slide2_title = Text(
            "Test Set Performance",
            font="Arial",
            font_size=34,
            weight=BOLD,
            color=WHITE,
        ).move_to(UP * 3.15)

        slide2_subtitle = Text(
            "Evaluation on 11,276 test examples",
            font="Arial",
            font_size=18,
            color=GRAY,
        ).next_to(slide2_title, DOWN, buff=0.12)

        self.play(
            FadeIn(slide2_title),
            FadeIn(slide2_subtitle),
            run_time=0.8,
        )

        # Fixed-layout card: no automatic vertical arrangement
        def compact_metric_card(
            title,
            original,
            reversed_,
            difference,
            color,
        ):

            box = RoundedRectangle(
                width=5.35,
                height=1.50,
                corner_radius=0.14,
                stroke_color=color,
                stroke_width=2,
                fill_color=color,
                fill_opacity=0.055,
            )

            heading = Text(
                title,
                font="Arial",
                font_size=19,
                weight=BOLD,
                color=color,
            )

            heading.move_to(
                box.get_top() + DOWN * 0.32
            )

            original_text = Text(
                f"Original: {original}",
                font="Arial",
                font_size=15,
                color=WHITE,
            )

            reversed_text = Text(
                f"Reversed: {reversed_}",
                font="Arial",
                font_size=15,
                color=WHITE,
            )

            values = VGroup(
                original_text,
                reversed_text,
            ).arrange(
                RIGHT,
                buff=0.22,
            )

            values.scale_to_fit_width(4.95)

            values.move_to(
                box.get_center() + DOWN * 0.02
            )

            delta = Text(
                difference,
                font="Arial",
                font_size=16,
                weight=BOLD,
                color=GREEN,
            )

            delta.move_to(
                box.get_bottom() + UP * 0.28
            )

            return VGroup(
                box,
                heading,
                values,
                delta,
            )

        # Create cards
        test_loss_card = compact_metric_card(
            "TEST LOSS",
            "4.0416",
            "4.0102",
            "0.78% lower",
            BLUE,
        )

        perplexity_card = compact_metric_card(
            "PERPLEXITY",
            "56.92",
            "55.16",
            "3.09% lower",
            PURPLE,
        )

        bleu_card = compact_metric_card(
            "BLEU",
            "1.4755",
            "1.5736",
            "+0.0982",
            YELLOW,
        )

        chrf_card = compact_metric_card(
            "chrF",
            "18.5056",
            "19.2322",
            "+0.7266",
            GREEN,
        )

        # Explicit card positions
        test_loss_card.move_to(
            LEFT * 2.85 + UP * 0.95
        )

        perplexity_card.move_to(
            RIGHT * 2.85 + UP * 0.95
        )

        bleu_card.move_to(
            LEFT * 2.85 + DOWN * 0.85
        )

        chrf_card.move_to(
            RIGHT * 2.85 + DOWN * 0.85
        )

        # Animate cards
        for card in [
            test_loss_card,
            perplexity_card,
            bleu_card,
            chrf_card,
        ]:
            self.play(
                FadeIn(card, shift=UP * 0.10),
                run_time=0.55,
            )

        note = Text(
            "Lower is better for loss and perplexity; higher is better for BLEU and chrF.",
            font="Arial",
            font_size=15,
            color=GRAY,
        )

        note.scale_to_fit_width(11.5)
        note.move_to(DOWN * 2.15)

        self.play(FadeIn(note))
        self.wait(3)

        slide2 = VGroup(
            slide2_title,
            slide2_subtitle,
            test_loss_card,
            perplexity_card,
            bleu_card,
            chrf_card,
            note,
        )

        self.play(
            FadeOut(slide2),
            run_time=0.8,
        )

        # -------------------------------------------------
        # SLIDE 3: BOOTSTRAP CONFIDENCE INTERVALS
        # -------------------------------------------------

        slide3_title = make_title(
            "Paired Bootstrap Analysis",
            "200 resamples | 95% percentile confidence intervals",
        )

        self.play(FadeIn(slide3_title))

        # BLEU panel
        bleu_panel = RoundedRectangle(
            width=5.65,
            height=3.35,
            corner_radius=0.15,
            stroke_color=YELLOW,
            stroke_width=2,
            fill_color=YELLOW,
            fill_opacity=0.06,
        ).move_to(LEFT * 3.0 + UP * 0.25)

        bleu_heading = Text(
            "BLEU Difference",
            font="Arial",
            font_size=25,
            weight=BOLD,
            color=YELLOW,
        )

        bleu_heading.move_to(
            LEFT * 3.0 + UP * 1.25
        )

        bleu_value = Text(
            "+0.0982",
            font="Arial",
            font_size=38,
            weight=BOLD,
            color=WHITE,
        )

        bleu_value.move_to(
            LEFT * 3.0 + UP * 0.35
        )

        bleu_ci = Text(
            "95% CI: [0.0250, 0.1630]",
            font="Arial",
            font_size=20,
            color=GREEN,
        )

        bleu_ci.move_to(
            LEFT * 3.0 + DOWN * 0.35
        )

        bleu_status = Text(
            "Zero excluded",
            font="Arial",
            font_size=19,
            color=GREEN,
            weight=BOLD,
        )

        bleu_status.move_to(
            LEFT * 3.0 + DOWN * 1.05
        )

        # chrF panel
        chrf_panel = RoundedRectangle(
            width=5.65,
            height=3.35,
            corner_radius=0.15,
            stroke_color=GREEN,
            stroke_width=2,
            fill_color=GREEN,
            fill_opacity=0.06,
        ).move_to(RIGHT * 3.0 + UP * 0.25)

        chrf_heading = Text(
            "chrF Difference",
            font="Arial",
            font_size=25,
            weight=BOLD,
            color=GREEN,
        )

        chrf_heading.move_to(
            RIGHT * 3.0 + UP * 1.25
        )

        chrf_value = Text(
            "+0.7266",
            font="Arial",
            font_size=38,
            weight=BOLD,
            color=WHITE,
        )

        chrf_value.move_to(
            RIGHT * 3.0 + UP * 0.35
        )

        chrf_ci = Text(
            "95% CI: [0.6340, 0.8288]",
            font="Arial",
            font_size=20,
            color=GREEN,
        )

        chrf_ci.move_to(
            RIGHT * 3.0 + DOWN * 0.35
        )

        chrf_status = Text(
            "Zero excluded",
            font="Arial",
            font_size=19,
            color=GREEN,
            weight=BOLD,
        )

        chrf_status.move_to(
            RIGHT * 3.0 + DOWN * 1.05
        )

        panels = VGroup(
            bleu_panel,
            chrf_panel,
        )

        self.play(
            FadeIn(panels),
            run_time=0.8,
        )

        self.play(
            FadeIn(bleu_heading),
            FadeIn(chrf_heading),
        )

        self.play(
            FadeIn(bleu_value, scale=0.8),
            FadeIn(chrf_value, scale=0.8),
        )

        self.play(
            FadeIn(bleu_ci),
            FadeIn(chrf_ci),
        )

        self.play(
            FadeIn(bleu_status),
            FadeIn(chrf_status),
        )

        # Methodological limitation
        limitation = Text(
            "Bootstrap captures test-sample uncertainty, not variation across training seeds.",
            font="Arial",
            font_size=17,
            color=GRAY,
        )

        limitation.scale_to_fit_width(12.3)
        limitation.to_edge(DOWN, buff=0.22)

        self.play(FadeIn(limitation))

        self.wait(3)

        # -------------------------------------------------
        # FINAL CONCLUSION
        # -------------------------------------------------

        final_title = Text(
            "Consistent Improvement with Source Reversal",
            font="Arial",
            font_size=32,
            weight=BOLD,
            color=GREEN,
        )

        final_title.move_to(UP * 0.75)

        final_subtitle = Text(
            "All evaluated metrics favor the reversed-source condition.",
            font="Arial",
            font_size=22,
            color=WHITE,
        )

        final_subtitle.next_to(
            final_title,
            DOWN,
            buff=0.3,
        )

        final_caveat = Text(
            "Preliminary evidence from a single training seed.",
            font="Arial",
            font_size=18,
            color=GRAY,
        )

        final_caveat.next_to(
            final_subtitle,
            DOWN,
            buff=0.45,
        )

        self.play(
            FadeOut(
                VGroup(
                    slide3_title,
                    panels,
                    bleu_heading,
                    chrf_heading,
                    bleu_value,
                    chrf_value,
                    bleu_ci,
                    chrf_ci,
                    bleu_status,
                    chrf_status,
                    limitation,
                )
            ),
            run_time=0.8,
        )

        self.play(
            FadeIn(final_title, shift=UP * 0.2),
            FadeIn(final_subtitle),
            FadeIn(final_caveat),
            run_time=1.2,
        )

        self.wait(3)
