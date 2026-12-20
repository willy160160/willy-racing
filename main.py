from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, RoundedRectangle
from random import uniform

class Race(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.car = 0.5
        self.level = 1
        self.score = 0
        self.enemies = []
        self.running = False
        Clock.schedule_interval(self.update, 1/60)

    def move(self, d):
        self.car = max(0.15, min(0.85, self.car + d*0.15))

    def update(self, dt):
        if not self.running:
            return
        self.score += 1
        self.level = min(10000, 1 + self.score//500)
        for e in self.enemies:
            e[1] -= dt * (0.3 + self.level/8000)
        self.enemies = [e for e in self.enemies if e[1] > -0.1]
        if uniform(0, 1) < 0.025:
            self.enemies.append([uniform(0.15, 0.85), 1.0])
        for e in self.enemies:
            if abs(e[0]-self.car)<0.12 and abs(e[1]-0.15)<0.1:
                self.running = False
        self.draw()

    def draw(self):
        self.canvas.clear()
        with self.canvas:
            Color(0.1, 0.45, 0.15)
            Rectangle(pos=self.pos, size=self.size)
            Color(0.2, 0.2, 0.2)
            Rectangle(pos=(self.x+self.width*.1,self.y),
                      size=(self.width*.8,self.height))
            for e in self.enemies:
                Color(1,0,0)
                RoundedRectangle(pos=(self.x+self.width*e[0],
                    self.y+self.height*e[1]), size=(35,55))
            Color(0,0.5,1)
            RoundedRectangle(pos=(self.x+self.width*self.car,
                self.y+self.height*.15), size=(45,70))

class Willy(App):
    def build(self):
        root=BoxLayout(orientation="vertical")
        self.hud=Label(text="WILLY RACING | LEVEL 1")
        root.add_widget(self.hud)
        self.race=Race()
        root.add_widget(self.race)
        buttons=BoxLayout(size_hint_y=.15)
        left=Button(text="LEFT")
        start=Button(text="START")
        right=Button(text="RIGHT")
        left.bind(on_press=lambda x:self.race.move(-1))
        right.bind(on_press=lambda x:self.race.move(1))
        start.bind(on_press=lambda x:self.start())
        buttons.add_widget(left)
        buttons.add_widget(start)
        buttons.add_widget(right)
        root.add_widget(buttons)
        Clock.schedule_interval(self.hud_update, .2)
        return root

    def start(self):
        self.race.running=True

    def hud_update(self,dt):
        self.hud.text=f"WILLY RACING | LEVEL {self.race.level}/10000"

Willy().run()
