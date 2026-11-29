import ast
import operator
import math
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.utils import escape_markup

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}
def calcular(conta):
    try:
        if len(conta) > 200: raise ValueError()
        tree = ast.parse(conta, mode='eval')
        if sum(1 for _ in ast.walk(tree)) > 80: raise ValueError()
        def resolver(no):
            if isinstance(no, ast.Expression): return resolver(no.body)
            if isinstance(no, ast.Constant) and type(no.value) in (int, float):
                r = no.value
            elif isinstance(no, ast.UnaryOp) and isinstance(no.op, (ast.UAdd, ast.USub)):
                r = resolver(no.operand) * (-1 if isinstance(no.op, ast.USub) else 1)
            elif isinstance(no, ast.BinOp) and type(no.op) in OPS:
                a, b = resolver(no.left), resolver(no.right)
                if isinstance(no.op, ast.Pow) and abs(b) > 100: raise ValueError()
                r = OPS[type(no.op)](a, b)
            else: raise ValueError()
            if type(r) not in (int, float) or abs(r) > 1e100 or not math.isfinite(r): raise ValueError()
            return r
        return str(resolver(tree))
    except (ValueError, SyntaxError, ArithmeticError, RecursionError, TypeError):
        return 'Não consegui resolver essa conta.'

RESPOSTAS = {
    'raiz quadrada': 'A raiz quadrada é um número que multiplicado por ele mesmo resulta no valor original.',
    'fotossíntese': 'Fotossíntese é o processo em que as plantas usam luz, água e gás carbônico para produzir alimento.',
    'gravidade': 'Gravidade é a atração entre corpos que possuem massa.',
    'português': 'Português estuda gramática, interpretação e literatura.',
    'história': 'História estuda os acontecimentos e sociedades do passado.',
    'matemática': 'Matemática estuda números, operações e geometria.',
    'ajuda': 'Digite: conta 10*5, matemática, história ou fotossíntese.'
}
def responder(pergunta):
    p = pergunta.strip().lower()
    if p.startswith('conta '): return calcular(p[6:])
    if p in ('sair', 'tchau'): return 'Bons estudos! Até mais!'
    for chave, resposta in RESPOSTAS.items():
        if chave in p: return resposta
    return 'Olá! Sou NEXUS, sua inteligência artificial.'

class NexusApp(App):
    def build(self):
        self.title = 'NEXUS Study AI'
        Window.clearcolor = (.055, .10, .075, 1)
        Window.softinput_mode = 'resize'
        root = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(8))
        header = BoxLayout(size_hint_y=None, height=dp(72), spacing=dp(12))
        header.add_widget(Image(source='logo.png', size_hint_x=None, width=dp(72)))
        header.add_widget(Label(text='[b]NEXUS STUDY AI[/b]\nOffline • V1.0', markup=True, color=(.55, .9, .38, 1), font_size=dp(17)))
        root.add_widget(header)
        self.scroll = ScrollView(do_scroll_x=False)
        self.chat = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(12), padding=dp(8))
        self.chat.bind(minimum_height=self.chat.setter('height'))
        self.scroll.add_widget(self.chat)
        root.add_widget(self.scroll)
        bar = BoxLayout(size_hint_y=None, height=dp(52), spacing=dp(8))
        self.field = TextInput(hint_text='Digite sua pergunta...', multiline=False, font_size=dp(16), padding=[dp(10), dp(14)], background_color=(.13,.20,.15,1), foreground_color=(1,1,1,1), cursor_color=(.5,1,.4,1), hint_text_color=(.65,.75,.65,1))
        self.field.bind(on_text_validate=self.enviar)
        btn = Button(text='Enviar', size_hint_x=None, width=dp(85), background_normal='', background_color=(.08,.65,.32,1))
        btn.bind(on_release=self.enviar)
        bar.add_widget(self.field); bar.add_widget(btn); root.add_widget(bar)
        self.mensagem('NEXUS', 'Olá! Como posso ajudar nos estudos? Digite ajuda para começar.')
        return root
    def mensagem(self, autor, texto):
        cor = '83dc60' if autor == 'NEXUS' else 'b8d9ff'
        label = Label(text=f'[color={cor}][b]{autor}[/b][/color]\n{escape_markup(str(texto))}', markup=True, size_hint_y=None, halign='left', valign='middle', font_size=dp(16))
        label.bind(width=lambda w,v: setattr(w,'text_size',(v,None)))
        label.bind(texture_size=lambda w,v: setattr(w,'height',v[1]+dp(12)))
        self.chat.add_widget(label)
        self.scroll.scroll_y = 0
    def enviar(self, *_):
        pergunta = self.field.text.strip()
        if not pergunta: return
        self.field.text = ''
        self.mensagem('Você', pergunta)
        self.mensagem('NEXUS', responder(pergunta))

if __name__ == '__main__': NexusApp().run()
