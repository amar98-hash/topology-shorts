"""Episode 001: a constructive homeomorphism, with explicit inverse."""
from manim import *
import numpy as np
from style import ShortScene, label, at, fit, SAFE_X, BLUE, TEAL, INK, MUTED, GOLD


class SmokeTest(ShortScene):
    def construct(self):
        self.header("TEST")
        self.add(at(label("Vertical render OK", 48), 2.5))
        self.play(Create(Circle(radius=2,color=BLUE).move_to([SAFE_X,0,0])),run_time=1)
        self.play(Write(at(MathTex(r"\pi_1(S^1)\cong\mathbb Z",color=INK),-3)),run_time=1)
        self.wait(1)


class Homeomorphism(ShortScene):
    def construct(self):
        self.header()
        # 0–6: hook
        title = at(label("Same space?", 66), 4.4)
        c = Circle(radius=1.35, color=BLUE).move_to([SAFE_X,1.6,0])
        s = Square(side_length=2.7,color=TEAL).move_to([SAFE_X,-2,0])
        question = at(label("Circle and square boundary", 36, MUTED), -4.4)
        self.play(FadeIn(title),Create(c),Create(s),run_time=2)
        self.play(FadeIn(question),run_time=1)
        self.wait(3)
        # 6–20: constructive radial deformation
        self.play(FadeOut(c,s,question,title),run_time=1)
        title2 = at(label("Stretch along each ray", 48),4.4)
        self.play(FadeIn(title2),run_time=1)
        t = ValueTracker(0)
        theta = np.linspace(0,TAU,241)
        unit = np.column_stack((np.cos(theta),np.sin(theta),np.zeros_like(theta)))
        edge = unit / np.max(np.abs(unit),axis=1)[:,None]
        center = np.array([SAFE_X,0.8,0])
        def contour():
            pts = center + 2.0*((1-t.get_value())*unit+t.get_value()*edge)
            return VMobject(color=BLUE,stroke_width=5).set_points_as_corners(pts)
        curve = always_redraw(contour)
        a = PI/5
        u = np.array([np.cos(a),np.sin(a),0])
        v = u / np.max(np.abs(u))
        def location():
            return center + 2*((1-t.get_value())*u+t.get_value()*v)
        ray = always_redraw(lambda: Line(center,location(),color=GOLD,stroke_width=3))
        dot = always_redraw(lambda: Dot(location(),radius=.09,color=GOLD))
        source = Circle(radius=2,color=MUTED,stroke_opacity=.35).move_to(center)
        cap = at(label("Each ray meets both boundaries once", 34, MUTED),-3.5)
        self.add(source,curve,ray,dot)
        self.play(FadeIn(cap),run_time=1)
        self.play(t.animate.set_value(1),run_time=5,rate_func=smooth)
        self.wait(6)
        # 20–37: exact maps (not merely a morph)
        self.remove(source,curve,ray,dot)
        self.play(FadeOut(title2,cap),run_time=1)
        title3 = at(label("The exact map", 54),4.4)
        f = at(fit(MathTex(r"f(x)=\frac{x}{\|x\|_\infty}",color=BLUE,font_size=64)),2.4)
        finv = at(fit(MathTex(r"f^{-1}(y)=\frac{y}{\|y\|_2}",color=TEAL,font_size=64)),.35)
        condition = at(fit(MathTex(r"\|x\|_2=1,\quad \|y\|_\infty=1",color=MUTED,font_size=46)),-1.45)
        reason = at(label("Both denominators are nonzero",35),-3.4)
        self.play(FadeIn(title3),Write(f),run_time=3)
        self.play(Write(finv),run_time=3)
        self.play(Write(condition),FadeIn(reason),run_time=2)
        self.wait(8)
        # 37–52: connect the proof steps to the definition
        self.play(FadeOut(title3,f,finv,condition,reason),run_time=1)
        title4 = at(label("Homeomorphism",58),4.4)
        items = VGroup(*[label(x,42,color) for x,color in [
            ("1.  Continuous map",BLUE),
            ("2.  Bijective map",INK),
            ("3.  Continuous inverse",TEAL)]])
        items.arrange(DOWN,aligned_edge=LEFT,buff=.6).move_to([SAFE_X,1,0])
        theorem = at(fit(MathTex(r"S^1\cong\partial[-1,1]^2",color=GOLD,font_size=59)),-2.8)
        self.play(FadeIn(title4),run_time=1)
        for item in items:
            self.play(FadeIn(item,shift=UP*.12),run_time=2)
        self.play(Write(theorem),run_time=2)
        self.wait(5)
        # 52–60: close and tease
        self.play(FadeOut(title4,items,theorem),run_time=1)
        final = at(label("Different geometry.\nSame topology.",53),1.8)
        next_ = at(label("Next: when loops cannot shrink",36,TEAL),-1.9)
        self.play(FadeIn(final),run_time=2)
        self.play(FadeIn(next_),run_time=1)
        self.wait(4)
