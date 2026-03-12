from manim import *


class EIXSeriesToEulerIdentity(Scene):
    REAL_COLOR = ORANGE
    IMAG_COLOR = BLUE

    def _styled_math(self, tex: str, scale: float = 0.95) -> MathTex:
        expr = MathTex(tex).scale(scale)
        expr.set_color_by_tex("i", self.IMAG_COLOR)
        return expr

    def _write_beat(self, objects: VGroup, run_time: float = 1.6, wait_time: float = 0.6) -> None:
        for mob in objects:
            self.play(Write(mob), run_time=run_time)
        self.wait(wait_time)

    # setup
    def _build_beat_1(self) -> VGroup:
        title = Text("From Taylor Series to Euler's Formula", font_size=40).to_edge(UP)
        base_series = self._styled_math(r"e^{ix}=\sum_{n=0}^{\infty}\frac{(ix)^n}{n!}").next_to(title, DOWN, buff=0.7)
        return VGroup(title, base_series)

    def _build_beat_2(self) -> VGroup:
        expanded = self._styled_math(
            r"e^{ix}=1+ix+\frac{(ix)^2}{2!}+\frac{(ix)^3}{3!}+\frac{(ix)^4}{4!}+\cdots",
            scale=0.86,
        ).to_edge(UP, buff=1.8)

        powers = self._styled_math(r"i^2=-1,\quad i^3=-i,\quad i^4=1", scale=0.86).next_to(expanded, DOWN, buff=0.6)

        simplified = self._styled_math(
            r"e^{ix}=1+ix-\frac{x^2}{2!}-\frac{ix^3}{3!}+\frac{x^4}{4!}+\cdots",
            scale=0.86,
        ).next_to(powers, DOWN, buff=0.6)

        return VGroup(expanded, powers, simplified)

    def _build_beat_3(self) -> VGroup:
        split_title = Text("Split real and imaginary parts", font_size=34).to_edge(UP)

        real_line = self._styled_math(
            r"\text{real part: }1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots",
            scale=0.9,
        ).next_to(split_title, DOWN, buff=0.7)
        real_line.set_color_by_tex("real part", self.REAL_COLOR)
        real_line.set_color_by_tex(r"1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots", self.REAL_COLOR)

        imag_line = self._styled_math(
            r"\text{imaginary part: }i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)",
            scale=0.9,
        ).next_to(real_line, DOWN, buff=0.5)
        imag_line.set_color_by_tex("imaginary part", self.IMAG_COLOR)
        imag_line.set_color_by_tex(r"x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots", self.IMAG_COLOR)

        cosine_id = self._styled_math(
            r"\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots",
            scale=0.9,
        ).next_to(imag_line, DOWN, buff=0.7)
        cosine_id.set_color(self.REAL_COLOR)

        sine_id = self._styled_math(
            r"\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots",
            scale=0.9,
        ).next_to(cosine_id, DOWN, buff=0.45)
        sine_id.set_color(self.IMAG_COLOR)

        combined = self._styled_math(r"e^{ix}=\cos x+i\sin x", scale=1.0).next_to(sine_id, DOWN, buff=0.7)

        real_box = SurroundingRectangle(real_line, buff=0.12, color=self.REAL_COLOR)
        imag_box = SurroundingRectangle(imag_line, buff=0.12, color=self.IMAG_COLOR)

        return VGroup(split_title, real_line, imag_line, real_box, imag_box, cosine_id, sine_id, combined)

    def _build_beat_4(self) -> VGroup:
        substitution_label = Text("Set x = π", font_size=34).to_edge(UP)

        substitution = self._styled_math(
            r"e^{i\pi}=\cos(\pi)+i\sin(\pi)",
            scale=0.98,
        ).next_to(substitution_label, DOWN, buff=0.7)

        evaluate = self._styled_math(
            r"e^{i\pi}=-1+0i=-1",
            scale=0.98,
        ).next_to(substitution, DOWN, buff=0.65)

        euler_identity = self._styled_math(r"e^{i\pi}+1=0", scale=1.2).next_to(evaluate, DOWN, buff=0.9)

        return VGroup(substitution_label, substitution, evaluate, euler_identity)

    # animation + final hold
    def construct(self):
        beat_1 = self._build_beat_1()
        self._write_beat(beat_1, run_time=1.3, wait_time=0.8)

        self.remove(beat_1)
        beat_2 = self._build_beat_2()
        self._write_beat(beat_2, run_time=1.2, wait_time=0.8)

        self.remove(beat_2)
        beat_3 = self._build_beat_3()
        self._write_beat(beat_3, run_time=1.05, wait_time=0.8)

        self.remove(beat_3)
        beat_4 = self._build_beat_4()
        self._write_beat(beat_4, run_time=1.2, wait_time=1.0)

        final_top = self._styled_math(r"e^{ix}=\cos x+i\sin x", scale=0.9).to_edge(UP, buff=0.7)
        final_main = self._styled_math(r"e^{i\pi}+1=0", scale=1.35)

        self.remove(beat_4)
        self.play(Write(final_top), run_time=1.2)
        self.play(Write(final_main), run_time=1.4)
        self.wait(2.5)
