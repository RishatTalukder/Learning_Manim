from manim import *
import numpy as np

class LinearRegressionShowcase(Scene):
    def construct(self):
        # ============================================================
        # SECTION 1: Title Screen
        # ============================================================
        title = Text("Linear Regression", font_size=60, color=BLUE)
        subtitle = Text("A Complete Visual Guide", font_size=36, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))
        self.wait(0.5)

        # ============================================================
        # SECTION 2: What is Linear Regression?
        # ============================================================
        heading = Text("What is Linear Regression?", font_size=42, color=YELLOW)
        heading.to_edge(UP)
        self.play(Write(heading))

        explanation_lines = [
            "Given a set of data points,",
            "find the 'best-fit' straight line",
            "that describes the relationship",
            "between x and y."
        ]
        explanation = VGroup(*[
            Text(line, font_size=30) for line in explanation_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        explanation.next_to(heading, DOWN, buff=0.8)

        for line in explanation:
            self.play(Write(line), run_time=0.8)
        self.wait(1.5)

        line_eq = MathTex(r"\hat{y} = mx + b", font_size=60, color=GREEN)
        line_eq.next_to(explanation, DOWN, buff=0.8)
        box = SurroundingRectangle(line_eq, color=GREEN, buff=0.2)
        self.play(Write(line_eq), Create(box))
        self.wait(2)
        self.play(FadeOut(heading), FadeOut(explanation), FadeOut(line_eq), FadeOut(box))
        self.wait(0.5)

        # ============================================================
        # SECTION 3: The Data
        # ============================================================
        heading2 = Text("Step 1: The Data", font_size=42, color=YELLOW)
        heading2.to_edge(UP)
        self.play(Write(heading2))

        # Raw data
        np.random.seed(42)
        x_data = np.array([1, 2, 3, 4, 5, 6, 7, 8])
        y_data = np.array([2.1, 3.8, 5.2, 7.1, 8.0, 9.5, 11.2, 13.1])
        n = len(x_data)

        # Create data table
        table_data = [["$x$", "$y$"]] + [
            [f"{x:.0f}", f"{y:.1f}"] for x, y in zip(x_data, y_data)
        ]

        table = MathTable(
            [[f"{x:.0f}", f"{y:.1f}"] for x, y in zip(x_data, y_data)],
            col_labels=[MathTex("x"), MathTex("y")],
            include_outer_lines=True,
        ).scale(0.45)
        table.to_edge(LEFT).shift(RIGHT * 0.5 + DOWN * 0.3)

        self.play(Create(table), run_time=2)
        self.wait(1)

        # Create axes and plot points
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 15, 2],
            x_length=6,
            y_length=5,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=True,
        )
        axes.to_edge(RIGHT).shift(LEFT * 0.5 + DOWN * 0.3)
        x_label = axes.get_x_axis_label(MathTex("x", font_size=30))
        y_label = axes.get_y_axis_label(MathTex("y", font_size=30))

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1.5)

        dots = VGroup()
        for x, y in zip(x_data, y_data):
            dot = Dot(axes.c2p(x, y), color=BLUE, radius=0.08)
            dots.add(dot)

        for dot in dots:
            self.play(FadeIn(dot, scale=1.5), run_time=0.3)
        self.wait(1.5)

        self.play(FadeOut(table), FadeOut(heading2))
        self.wait(0.5)

        # ============================================================
        # SECTION 4: The Goal — Minimize Error
        # ============================================================
        heading3 = Text("Step 2: The Goal", font_size=42, color=YELLOW)
        heading3.to_edge(UP)
        self.play(Write(heading3))

        # Show a bad fit line first
        bad_line = axes.plot(lambda x: 0.5 * x + 5, x_range=[0, 10], color=RED)
        bad_label = Text("Bad fit?", font_size=28, color=RED)
        bad_label.next_to(bad_line, UP).shift(LEFT)

        self.play(Create(bad_line), Write(bad_label), run_time=1)
        self.wait(1)

        # Show residuals for bad line
        bad_residuals = VGroup()
        for x, y in zip(x_data, y_data):
            y_pred = 0.5 * x + 5
            line_seg = DashedLine(
                axes.c2p(x, y), axes.c2p(x, y_pred),
                color=RED, stroke_width=2
            )
            bad_residuals.add(line_seg)

        self.play(Create(bad_residuals), run_time=1.5)

        residual_text = Text("These gaps are 'residuals' (errors)", font_size=24, color=RED)
        residual_text.to_edge(LEFT).shift(DOWN * 0.5 + UP * 3)

        self.play(Write(residual_text))
        self.wait(1.5)

        self.play(
            FadeOut(bad_line), FadeOut(bad_label),
            FadeOut(bad_residuals), FadeOut(residual_text)
        )
        self.wait(0.5)

        # ============================================================
        # SECTION 5: Trying Different Lines (Animation)
        # ============================================================
        goal_text = MathTex(
            r"\text{Minimize } S = \sum_{i=1}^{n}(y_i - \hat{y}_i)^2",
            font_size=36, color=GREEN
        )
        goal_text.to_edge(LEFT).shift(UP * 2)
        goal_box = SurroundingRectangle(goal_text, color=GREEN, buff=0.15)
        self.play(Write(goal_text), Create(goal_box))
        self.wait(1)

        # Animate line rotating to find best fit
        m_tracker = ValueTracker(0.3)
        b_tracker = ValueTracker(1.0)

        dynamic_line = always_redraw(
            lambda: axes.plot(
                lambda x: m_tracker.get_value() * x + b_tracker.get_value(),
                x_range=[0, 10], color=YELLOW, stroke_width=3
            )
        )

        dynamic_residuals = always_redraw(
            lambda: VGroup(*[
                Line(
                    axes.c2p(x, y),
                    axes.c2p(x, m_tracker.get_value() * x + b_tracker.get_value()),
                    color=ORANGE, stroke_width=2
                )
                for x, y in zip(x_data, y_data)
            ])
        )

        # SSE display
        sse_label = always_redraw(
            lambda: MathTex(
                f"S = {sum((y - (m_tracker.get_value() * x + b_tracker.get_value()))**2 for x, y in zip(x_data, y_data)):.2f}",
                font_size=32, color=ORANGE
            ).to_edge(LEFT).shift(UP * 0.5)
        )

        self.play(Create(dynamic_line), Create(dynamic_residuals), Write(sse_label))
        self.wait(0.5)

        # Animate trying different slopes and intercepts
        self.play(m_tracker.animate.set_value(1.0), b_tracker.animate.set_value(3.0), run_time=2)
        self.wait(0.5)
        self.play(m_tracker.animate.set_value(2.0), b_tracker.animate.set_value(-1.0), run_time=2)
        self.wait(0.5)
        self.play(m_tracker.animate.set_value(0.8), b_tracker.animate.set_value(4.0), run_time=2)
        self.wait(0.5)

        # Now animate to the best fit
        # Calculate best fit: m and b using formulas
        x_mean = np.mean(x_data)
        y_mean = np.mean(y_data)
        m_best = np.sum((x_data - x_mean) * (y_data - y_mean)) / np.sum((x_data - x_mean) ** 2)
        b_best = y_mean - m_best * x_mean

        converge_text = Text("Converging to best fit...", font_size=28, color=GREEN)
        converge_text.to_edge(LEFT).shift(DOWN * 0.5)
        self.play(Write(converge_text))

        self.play(
            m_tracker.animate.set_value(m_best),
            b_tracker.animate.set_value(b_best),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)

        best_text = Text("Best Fit!", font_size=32, color=GREEN)
        best_text.to_edge(LEFT).shift(DOWN * 1.5)
        self.play(Write(best_text))
        self.wait(1.5)

        self.play(
            FadeOut(heading3), FadeOut(goal_text), FadeOut(goal_box),
            FadeOut(sse_label), FadeOut(converge_text), FadeOut(best_text),
            FadeOut(dynamic_line), FadeOut(dynamic_residuals),
            FadeOut(dots), FadeOut(axes), FadeOut(x_label), FadeOut(y_label)
        )
        self.wait(0.5)

        # ============================================================
        # SECTION 6: Deriving the Formulas (Full Math)
        # ============================================================
        heading4 = Text("Step 3: The Mathematics", font_size=42, color=YELLOW)
        heading4.to_edge(UP)
        self.play(Write(heading4))

        # Cost function
        step1 = MathTex(
            r"S(m, b) = \sum_{i=1}^{n} (y_i - (mx_i + b))^2",
            font_size=38
        )
        step1.next_to(heading4, DOWN, buff=0.7)
        step1_label = Text("Sum of Squared Errors (SSE)", font_size=24, color=GRAY)
        step1_label.next_to(step1, DOWN, buff=0.3)

        self.play(Write(step1), run_time=1.5)
        self.play(FadeIn(step1_label))
        self.wait(2)

        # Partial derivatives
        step2_title = Text("Take partial derivatives and set to zero:", font_size=28, color=TEAL)
        step2_title.next_to(step1_label, DOWN, buff=0.6)
        self.play(Write(step2_title))

        partial_m = MathTex(
            r"\frac{\partial S}{\partial m} = -2\sum_{i=1}^{n} x_i(y_i - mx_i - b) = 0",
            font_size=34
        )
        partial_b = MathTex(
            r"\frac{\partial S}{\partial b} = -2\sum_{i=1}^{n} (y_i - mx_i - b) = 0",
            font_size=34
        )
        partials = VGroup(partial_m, partial_b).arrange(DOWN, buff=0.4)
        partials.next_to(step2_title, DOWN, buff=0.5)

        self.play(Write(partial_m), run_time=1.5)
        self.wait(0.5)
        self.play(Write(partial_b), run_time=1.5)
        self.wait(2)

        self.play(
            FadeOut(step1), FadeOut(step1_label), FadeOut(step2_title),
            FadeOut(partial_m), FadeOut(partial_b)
        )
        self.wait(0.3)

        # ============================================================
        # SECTION 7: Solving the Normal Equations
        # ============================================================
        heading5 = Text("Step 4: Solving for m and b", font_size=42, color=YELLOW)
        heading5.to_edge(UP)
        self.play(ReplacementTransform(heading4, heading5))

        # From partial_b = 0
        eq1_title = Text("From ∂S/∂b = 0:", font_size=28, color=TEAL)
        eq1_title.next_to(heading5, DOWN, buff=0.5).to_edge(LEFT).shift(RIGHT * 0.5)
        self.play(Write(eq1_title))

        eq1_steps = VGroup(
            MathTex(r"\sum (y_i - mx_i - b) = 0", font_size=32),
            MathTex(r"\sum y_i - m\sum x_i - nb = 0", font_size=32),
            MathTex(r"b = \bar{y} - m\bar{x}", font_size=36, color=GREEN),
        ).arrange(DOWN, buff=0.3)
        eq1_steps.next_to(eq1_title, DOWN, buff=0.4)

        for step in eq1_steps:
            self.play(Write(step), run_time=1)
            self.wait(0.5)

        b_box = SurroundingRectangle(eq1_steps[2], color=GREEN, buff=0.1)
        self.play(Create(b_box))
        self.wait(1.5)

        self.play(FadeOut(eq1_title), FadeOut(eq1_steps), FadeOut(b_box))

        # From partial_m = 0 (substituting b)
        eq2_title = Text("From ∂S/∂m = 0 (substituting b):", font_size=28, color=TEAL)
        eq2_title.next_to(heading5, DOWN, buff=0.5).to_edge(LEFT).shift(RIGHT * 0.5)
        self.play(Write(eq2_title))

        eq2_steps = VGroup(
            MathTex(r"\sum x_i(y_i - mx_i - b) = 0", font_size=32),
            MathTex(r"\sum x_i y_i - m\sum x_i^2 - b\sum x_i = 0", font_size=32),
            MathTex(r"m = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}", font_size=36, color=GREEN),
        ).arrange(DOWN, buff=0.3)
        eq2_steps.next_to(eq2_title, DOWN, buff=0.4)

        for step in eq2_steps:
            self.play(Write(step), run_time=1.2)
            self.wait(0.5)

        m_box = SurroundingRectangle(eq2_steps[2], color=GREEN, buff=0.1)
        self.play(Create(m_box))
        self.wait(2)

        # Show final formulas together
        self.play(FadeOut(eq2_title), FadeOut(eq2_steps), FadeOut(m_box))

        final_title = Text("The Formulas:", font_size=36, color=YELLOW)
        final_title.next_to(heading5, DOWN, buff=0.6)

        formula_m = MathTex(
            r"m = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n} (x_i - \bar{x})^2}",
            font_size=40, color=GREEN
        )
        formula_b = MathTex(
            r"b = \bar{y} - m\bar{x}",
            font_size=40, color=GREEN
        )
        formulas = VGroup(formula_m, formula_b).arrange(DOWN, buff=0.5)
        formulas.next_to(final_title, DOWN, buff=0.5)
        formulas_box = SurroundingRectangle(formulas, color=GOLD, buff=0.3)

        self.play(Write(final_title))
        self.play(Write(formula_m), run_time=1.5)
        self.play(Write(formula_b), run_time=1)
        self.play(Create(formulas_box))
        self.wait(2.5)

        self.play(FadeOut(VGroup(heading5, final_title, formulas, formulas_box)))
        self.wait(0.5)

        # ============================================================
        # SECTION 8: Numerical Calculation
        # ============================================================
        heading6 = Text("Step 5: Computing with Our Data", font_size=42, color=YELLOW)
        heading6.to_edge(UP)
        self.play(Write(heading6))

        # Show means
        means_text = VGroup(
            MathTex(
                rf"\bar{{x}} = \frac{{1}}{{{n}}} \sum x_i = \frac{{{np.sum(x_data):.0f}}}{{{n}}} = {x_mean:.1f}",
                font_size=34
            ),
            MathTex(
                rf"\bar{{y}} = \frac{{1}}{{{n}}} \sum y_i = \frac{{{np.sum(y_data):.1f}}}{{{n}}} = {y_mean:.3f}",
                font_size=34
            ),
        ).arrange(DOWN, buff=0.4)
        means_text.next_to(heading6, DOWN, buff=0.6)

        self.play(Write(means_text[0]), run_time=1.5)
        self.play(Write(means_text[1]), run_time=1.5)
        self.wait(1.5)

        # Show numerator and denominator computation
        numerator_val = np.sum((x_data - x_mean) * (y_data - y_mean))
        denominator_val = np.sum((x_data - x_mean) ** 2)

        calc_num = MathTex(
            rf"\sum (x_i - \bar{{x}})(y_i - \bar{{y}}) = {numerator_val:.3f}",
            font_size=32
        )
        calc_den = MathTex(
            rf"\sum (x_i - \bar{{x}})^2 = {denominator_val:.2f}",
            font_size=32
        )
        calc_m = MathTex(
            rf"m = \frac{{{numerator_val:.3f}}}{{{denominator_val:.2f}}} = {m_best:.4f}",
            font_size=36, color=GREEN
        )
        calc_b = MathTex(
            rf"b = {y_mean:.3f} - {m_best:.4f} \times {x_mean:.1f} = {b_best:.4f}",
            font_size=36, color=GREEN
        )

        calcs = VGroup(calc_num, calc_den, calc_m, calc_b).arrange(DOWN, buff=0.35)
        calcs.next_to(means_text, DOWN, buff=0.5)

        for calc in calcs:
            self.play(Write(calc), run_time=1.2)
            self.wait(0.5)

        self.wait(1.5)

        # Final equation
        final_eq = MathTex(
            rf"\hat{{y}} = {m_best:.4f}x + {b_best:.4f}",
            font_size=44, color=GOLD
        )
        final_eq_box = SurroundingRectangle(final_eq, color=GOLD, buff=0.2)
        final_group = VGroup(final_eq, final_eq_box)
        final_group.next_to(calcs, DOWN, buff=0.5)

        self.play(Write(final_eq), Create(final_eq_box), run_time=1.5)
        self.wait(2)

        self.play(FadeOut(VGroup(heading6, means_text, calcs, final_group)))
        self.wait(0.5)

        # ============================================================
        # SECTION 9: Final Visualization
        # ============================================================
        heading7 = Text("The Result", font_size=42, color=YELLOW)
        heading7.to_edge(UP)
        self.play(Write(heading7))

        # Recreate axes and data
        axes2 = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 15, 2],
            x_length=8,
            y_length=5.5,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=True,
        ).shift(DOWN * 0.3)
        x_label2 = axes2.get_x_axis_label(MathTex("x", font_size=30))
        y_label2 = axes2.get_y_axis_label(MathTex("y", font_size=30))

        self.play(Create(axes2), Write(x_label2), Write(y_label2), run_time=1.5)

        dots2 = VGroup()
        for x, y in zip(x_data, y_data):
            dot = Dot(axes2.c2p(x, y), color=BLUE, radius=0.08)
            dots2.add(dot)

        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in dots2], lag_ratio=0.15), run_time=1.5)
        self.wait(0.5)

        # Best fit line
        best_line = axes2.plot(
            lambda x: m_best * x + b_best,
            x_range=[0, 10], color=GREEN, stroke_width=3
        )

        eq_label = MathTex(
            rf"\hat{{y}} = {m_best:.2f}x + {b_best:.2f}",
            font_size=32, color=GREEN
        )
        eq_label.next_to(axes2.c2p(6, m_best * 6 + b_best), UP + RIGHT, buff=0.3)

        self.play(Create(best_line), run_time=2)
        self.play(Write(eq_label))
        self.wait(1)

        # Show residuals
        residual_lines = VGroup()
        residual_squares = VGroup()
        for x, y in zip(x_data, y_data):
            y_pred = m_best * x + b_best
            line_seg = Line(
                axes2.c2p(x, y), axes2.c2p(x, y_pred),
                color=RED, stroke_width=2
            )
            residual_lines.add(line_seg)

            # Visual squares for squared errors
            side_length = abs(y - y_pred)
            # Convert to scene coordinates
            p1 = axes2.c2p(x, y)
            p2 = axes2.c2p(x, y_pred)
            pixel_height = np.linalg.norm(np.array(p1) - np.array(p2))
            square = Square(side_length=pixel_height, color=RED, fill_opacity=0.15, stroke_width=1)
            square.move_to(axes2.c2p(x + side_length / 2, (y + y_pred) / 2))
            # We'll just show the lines for clarity
            residual_squares.add(square)

        res_label = Text("Residuals (errors)", font_size=24, color=RED)
        res_label.to_corner(DL).shift(UP * 0.5)

        self.play(Create(residual_lines), Write(res_label), run_time=1.5)
        self.wait(1)

        # Show squared residuals as squares
        sq_label = Text("Squared errors (minimized!)", font_size=24, color=RED)
        sq_label.next_to(res_label, DOWN, buff=0.3)

        self.play(Create(residual_squares), Write(sq_label), run_time=2)
        self.wait(2)

        sse_val = sum((y - (m_best * x + b_best)) ** 2 for x, y in zip(x_data, y_data))
        sse_display = MathTex(
            rf"SSE = \sum e_i^2 = {sse_val:.4f}",
            font_size=32, color=ORANGE
        )
        sse_display.to_corner(DR).shift(UP * 0.5 + LEFT * 0.3)
        self.play(Write(sse_display))
        self.wait(2)

        self.play(FadeOut(residual_lines), FadeOut(residual_squares),
                  FadeOut(res_label), FadeOut(sq_label), FadeOut(sse_display))
        self.wait(0.5)

        # ============================================================
        # SECTION 10: R-squared
        # ============================================================
        r2_title = Text("How good is our fit? R² Score", font_size=32, color=YELLOW)
        r2_title.to_corner(DL).shift(UP * 1.5)
        self.play(Write(r2_title))

        ss_tot = np.sum((y_data - y_mean) ** 2)
        ss_res = np.sum((y_data - (m_best * x_data + b_best)) ** 2)
        r_squared = 1 - ss_res / ss_tot

        r2_formula = MathTex(
            r"R^2 = 1 - \frac{SS_{res}}{SS_{tot}} = 1 - \frac{\sum(y_i - \hat{y}_i)^2}{\sum(y_i - \bar{y})^2}",
            font_size=28
        )
        r2_formula.next_to(r2_title, DOWN, buff=0.3).to_edge(LEFT).shift(RIGHT * 0.3)

        r2_value = MathTex(
            rf"R^2 = 1 - \frac{{{ss_res:.4f}}}{{{ss_tot:.4f}}} = {r_squared:.4f}",
            font_size=32, color=GREEN
        )
        r2_value.next_to(r2_formula, DOWN, buff=0.3)

        self.play(Write(r2_formula), run_time=1.5)
        self.play(Write(r2_value), run_time=1.5)

        r2_interp = Text(f"Our model explains {r_squared * 100:.1f}% of the variance!", font_size=24, color=TEAL)
        r2_interp.next_to(r2_value, DOWN, buff=0.3)
        self.play(Write(r2_interp))
        self.wait(3)

        # ============================================================
        # SECTION 11: Prediction Example
        # ============================================================
        self.play(FadeOut(r2_title), FadeOut(r2_formula), FadeOut(r2_value), FadeOut(r2_interp))

        pred_title = Text("Making Predictions", font_size=32, color=YELLOW)
        pred_title.to_corner(DL).shift(UP * 1.5)
        self.play(Write(pred_title))

        x_pred = 9.0
        y_pred = m_best * x_pred + b_best

        pred_calc = MathTex(
            rf"\hat{{y}}(9) = {m_best:.2f} \times 9 + {b_best:.2f} = {y_pred:.2f}",
            font_size=30, color=ORANGE
        )
        pred_calc.next_to(pred_title, DOWN, buff=0.4)
        self.play(Write(pred_calc))

        # Show prediction point
        pred_dot = Dot(axes2.c2p(x_pred, y_pred), color=ORANGE, radius=0.12)
        pred_label = MathTex(f"({x_pred:.0f}, {y_pred:.1f})", font_size=24, color=ORANGE)
        pred_label.next_to(pred_dot, UP + RIGHT, buff=0.15)

        # Dashed lines to axes
        h_dash = DashedLine(axes2.c2p(0, y_pred), axes2.c2p(x_pred, y_pred), color=ORANGE, stroke_width=1.5)
        v_dash = DashedLine(axes2.c2p(x_pred, 0), axes2.c2p(x_pred, y_pred), color=ORANGE, stroke_width=1.5)

        self.play(Create(h_dash), Create(v_dash), run_time=1)
        self.play(FadeIn(pred_dot, scale=2), Write(pred_label), run_time=1)
        self.wait(2.5)

        # ============================================================
        # SECTION 12: Summary / Outro
        # ============================================================
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
        self.wait(0.5)

        summary_title = Text("Summary", font_size=48, color=BLUE)
        summary_title.to_edge(UP)
        self.play(Write(summary_title))

        summary_items = VGroup(
            MathTex(r"\text{1. Collect data points } (x_i, y_i)", font_size=32),
            MathTex(r"\text{2. Model: } \hat{y} = mx + b", font_size=32),
            MathTex(r"\text{3. Minimize SSE: } S = \sum(y_i - \hat{y}_i)^2", font_size=32),
            MathTex(r"\text{4. Solve: } m = \frac{\sum(x_i-\bar{x})(y_i-\bar{y})}{\sum(x_i-\bar{x})^2}", font_size=32),
            MathTex(r"\text{5. Intercept: } b = \bar{y} - m\bar{x}", font_size=32),
            MathTex(r"\text{6. Evaluate: } R^2 = 1 - \frac{SS_{res}}{SS_{tot}}", font_size=32),
            MathTex(r"\text{7. Predict new values!}", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        summary_items.next_to(summary_title, DOWN, buff=0.5)

        for item in summary_items:
            self.play(Write(item), run_time=0.8)
            self.wait(0.3)

        self.wait(2)

        # Final message
        thanks = Text("Thanks for watching!", font_size=48, color=GOLD)
        thanks.next_to(summary_items, DOWN, buff=0.8)
        self.play(Write(thanks), run_time=1.5)
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=2)
        self.wait(1)