from manim import *
import numpy as np


class TaylorSeriesEIX(Scene):
	SLOT_XS = np.array([-6.1, -4.95, -3.8, -2.55, -1.15, 0.25, 1.65, 3.05, 4.45, 5.85, 6.95])
	SERIES_SCALE = 0.56

	def color_ix_line(self, line: VGroup) -> VGroup:
		for term in line:
			term.set_color_by_tex("i", BLUE)
			term.set_color_by_tex("x", BLUE)
		return line

	def color_i_only(self, mob: Mobject) -> Mobject:
		mob.set_color_by_tex("i", BLUE)
		return mob

	def make_series_line(self, terms, y, scale=None):
		scale = scale or self.SERIES_SCALE
		line = VGroup()
		for term, x in zip(terms, self.SLOT_XS):
			piece = MathTex(term).scale(scale)
			piece.move_to([x, y, 0])
			line.add(piece)
		return line

	def transform_line(self, source: VGroup, target: VGroup, run_time=1.5):
		self.play(
			*[TransformMatchingTex(source_part, target_part) for source_part, target_part in zip(source, target)],
			run_time=run_time,
		)
		return source

	def duplicate_to_line(self, source: VGroup, target: VGroup, run_time=1.5, shift_time=0.8):
		duplicate = source.copy()
		self.add(duplicate)
		delta_y = target[0].get_y() - source[0].get_y()
		self.play(duplicate.animate.shift(DOWN * abs(delta_y)), run_time=shift_time)
		return self.transform_line(duplicate, target, run_time=run_time)

	def construct(self):
		title = Tex("Taylor Series for $e^{ix}$").to_edge(UP)
		corner_note = MathTex(r"i=\sqrt{-1},\; i^2=-1").scale(0.65).to_corner(UR)
		self.color_i_only(corner_note)

		self.play(Write(title), FadeIn(corner_note, shift=LEFT * 0.2), run_time=1.3)

		line1_terms = [
			r"e^x",
			r"=",
			r"1",
			r"+x",
			r"+\frac{x^2}{2!}",
			r"+\frac{x^3}{3!}",
			r"+\frac{x^4}{4!}",
			r"+\frac{x^5}{5!}",
			r"+\frac{x^6}{6!}",
			r"+\frac{x^7}{7!}",
			r"+\cdots",
		]
		line2_terms = [
			r"e^{ix}",
			r"=",
			r"1",
			r"+ix",
			r"+\frac{(ix)^2}{2!}",
			r"+\frac{(ix)^3}{3!}",
			r"+\frac{(ix)^4}{4!}",
			r"+\frac{(ix)^5}{5!}",
			r"+\frac{(ix)^6}{6!}",
			r"+\frac{(ix)^7}{7!}",
			r"+\cdots",
		]
		line2_clean_terms = [
			r"e^{ix}",
			r"=",
			r"1",
			r"+ix",
			r"+\frac{i^2x^2}{2!}",
			r"+\frac{i^3x^3}{3!}",
			r"+\frac{i^4x^4}{4!}",
			r"+\frac{i^5x^5}{5!}",
			r"+\frac{i^6x^6}{6!}",
			r"+\frac{i^7x^7}{7!}",
			r"+\cdots",
		]
		line3_terms = [
			r"e^{ix}",
			r"=",
			r"1",
			r"+ix",
			r"-\frac{x^2}{2!}",
			r"-\frac{ix^3}{3!}",
			r"+\frac{x^4}{4!}",
			r"+\frac{ix^5}{5!}",
			r"-\frac{x^6}{6!}",
			r"-\frac{ix^7}{7!}",
			r"+\cdots",
		]

		line1 = self.make_series_line(line1_terms, y=2.05)
		self.play(LaggedStart(*[Write(term) for term in line1], lag_ratio=0.08), run_time=2.1)
		self.wait(0.2)

		line2_target = self.color_ix_line(self.make_series_line(line2_terms, y=0.95))
		line2 = self.duplicate_to_line(line1, line2_target)
		self.wait(0.2)

		line2_clean_target = self.color_ix_line(self.make_series_line(line2_clean_terms, y=0.95))
		self.transform_line(line2, line2_clean_target, run_time=1.4)
		self.wait(0.2)

		line3_target = self.make_series_line(line3_terms, y=-0.15)
		line3_target[0].set_color_by_tex("i", BLUE)
		line3_target[0].set_color_by_tex("x", BLUE)
		for index in [3, 5, 7, 9]:
			line3_target[index].set_color(BLUE)
		line3 = self.duplicate_to_line(line2, line3_target)
		self.wait(0.2)

		odd_indices = [3, 5, 7, 9]
		even_indices = [2, 4, 6, 8]
		self.play(
			*[line3[index].animate.set_color(BLUE) for index in odd_indices],
			*[line3[index].animate.set_color(ORANGE) for index in even_indices],
			run_time=1.0,
		)

		self.play(
			*[line3[index].animate.shift(UP * 0.7) for index in odd_indices],
			*[line3[index].animate.shift(DOWN * 0.7) for index in even_indices],
			run_time=1.2,
		)

		odd_seed = VGroup(*[line3[index].copy() for index in odd_indices])
		even_seed = VGroup(*[line3[index].copy() for index in even_indices])
		self.add(odd_seed, even_seed)

		odd_cluster = MathTex(
			r"i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots\right)"
		).scale(0.8)
		odd_cluster.set_color(BLUE)
		odd_cluster.move_to([0.0, 0.95, 0])

		even_cluster = MathTex(
			r"1-\frac{x^2}{2!}+\frac{x^4}{4!}-\frac{x^6}{6!}+\cdots"
		).scale(0.8)
		even_cluster.set_color(ORANGE)
		even_cluster.move_to([0.0, -0.4, 0])

		self.play(
			TransformMatchingTex(odd_seed, odd_cluster),
			TransformMatchingTex(even_seed, even_cluster),
			FadeOut(line3, shift=DOWN * 0.1),
			run_time=1.8,
		)

		cos_label = MathTex(r"=\cos x").scale(0.8).set_color(ORANGE)
		cos_label.next_to(even_cluster, RIGHT, buff=0.3)
		isin_label = MathTex(r"=i\sin x").scale(0.8).set_color(BLUE)
		isin_label.next_to(odd_cluster, RIGHT, buff=0.3)
		self.play(Write(cos_label), Write(isin_label), run_time=1.0)

		self.play(FadeOut(line1), FadeOut(line2), run_time=0.6)
		cluster_group = VGroup(odd_cluster, even_cluster, cos_label, isin_label)
		self.play(cluster_group.animate.shift(UP * 0.45), run_time=0.8)

		identity_seed = VGroup(
			odd_cluster.copy(),
			even_cluster.copy(),
			cos_label.copy(),
			isin_label.copy(),
		)
		self.add(identity_seed)
		self.play(identity_seed.animate.shift(DOWN * 1.95), run_time=0.8)

		final_identity = MathTex(r"e^{ix}=\cos x+i\sin x").scale(0.95)
		final_identity.set_color_by_tex("i", BLUE)
		final_identity.set_color_by_tex("ix", BLUE)
		final_identity.move_to(identity_seed)
		self.play(TransformMatchingTex(identity_seed, final_identity), run_time=1.6)

		final_box = SurroundingRectangle(final_identity, buff=0.2, color=YELLOW)
		self.play(Create(final_box), run_time=0.8)

		pi_target = MathTex(r"e^{i\pi}=\cos(\pi)+i\sin(\pi)").scale(0.9)
		pi_target.set_color_by_tex("i", BLUE)
		pi_target.move_to(final_identity).shift(DOWN * 1.2)
		pi_line = final_identity.copy()
		self.add(pi_line)
		self.play(pi_line.animate.shift(DOWN * 1.2), run_time=0.8)
		self.play(TransformMatchingTex(pi_line, pi_target), run_time=1.4)

		euler_target = MathTex(r"e^{i\pi}=-1").scale(1.0)
		euler_target.set_color_by_tex("i", BLUE)
		euler_target.move_to(pi_line)
		self.play(TransformMatchingTex(pi_line, euler_target), run_time=1.3)
		self.play(Indicate(pi_line, color=YELLOW), run_time=0.8)
		self.wait(1.5)
