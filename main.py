import kivy
from kivy.app import App
from kivy.lang.builder import Builder
from kivy.core.window import Window
from kivy.uix.button import Button
from kivy.properties import ObjectProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.uix.textinput import TextInput

kv = Builder.load_file("gui.kv")

class Sc_Manager(ScreenManager):
    pass

class Graphic(BoxLayout):
    pass

class WidgetDrawer(Widget):
    pass

class BtnBackspace(Button):
    pass

class BtnSpace(Button):
    pass

class TxtFormula(TextInput):
    pass

class TxtEditor(TextInput):
    pass

class Sc_Menu(Screen):
    pass

class Sc_Calc_Cientifica(Screen):
    pass

class Sc_Calc_Grafica(Screen):
    pass

class Sc_Calculadora(Screen):
    txt_display = ObjectProperty(None)
    txt_saida = ObjectProperty(None)

class Calculadora(App):
    txt_display = ObjectProperty(None)
    num1 = None
    num2 = None
    op = None
    ligada = False
    fun = None
    valor = 0
    

    def tela_digitos(self, btn): 
        display = self.sm.get_screen('calculadora').txt_display       
        if self.se_ligada():
            self.sm.get_screen('calculadora').txt_display.text += btn.text
            if self.num1 != None:
                self.num2 = display.text
                print(self.num2)

    def funcoes(self, btn):
        self.fun = btn.text
        display = self.sm.get_screen('calculadora').txt_display
        if self.fun == "ON | CE":
            self.ligar()
        elif self.fun == "MRC":
            self.limpar_memoria()
            display.text = str(self.valor)
            self.num1 = None
            self.num2 = None
        elif self.fun == "M-":
            self.menos_memoria()            
            display.text = str(self.valor)
            self.num1 = None
            self.num2 = None
        elif self.fun == "M+":
            self.mais_memoria()            
            display.text = str(self.valor)
            self.num1 = None
            self.num2 = None
        elif self.fun == "OFF":
            self.desligar()
            self.num1 = None
            self.num2 = None
        elif self.fun == "=":
            self.igualdade(self.num1, self.num2)
    def operacoes(self, btn):
        display = self.sm.get_screen('calculadora').txt_display
        saida = self.sm.get_screen('calculadora').txt_saida
        self.op = btn.text
        if self.se_ligada():
            if self.op == "+":
                self.num1 = display.text
                display.text = ''
                print('soma')            
            elif self.op == "-":
                self.num1 = display.text
                display.text = ''
                print('diferença')
            elif self.op == "*":
                self.num1 = display.text
                display.text = ''
                print('produto')
            elif self.op == "÷":
                self.num1 = display.text
                display.text = ''
                print('razão')
            elif self.op == "%":
                self.num1 = display.text
                display.text = ''
                print('porcentagem')
            elif self.op == "√":
                self.num1 = display.text
                print('raiz quadrada')   
                try:
                    if float(self.num1) >= 0:              
                        self.raiz_quadrada(self.num1)
                    else:
                        print("Erro: Reinicie seu Cálculo.")
                        saida.text = "Erro: Reinicie seu Cálculo."
                except:
                    saida.text = "Erro: Reinicie seu Cálculo."
    def mais_memoria(self):
        display = self.sm.get_screen('calculadora').txt_display
        if display.text != '':
            self.valor += float(display.text)
    def menos_memoria(self):
        display = self.sm.get_screen('calculadora').txt_display
        if display.text != '':
            self.valor -= float(display.text)
    def limpar_memoria(self):
        self.valor = 0
    def se_ligada(self):
        if self.ligada == True:
            return True
        else:
            return False
    def ligar(self):        
        self.ligada = True
        self.sm.get_screen('calculadora').txt_display.text = '0'        
    def desligar(self):        
        self.ligada = False
        self.sm.get_screen('calculadora').txt_display.text = ''
    def raiz_quadrada(self, num1):
        display = self.sm.get_screen('calculadora').txt_display       
        saida = self.sm.get_screen('calculadora').txt_saida      
        if self.se_ligada():
            if self.num1 != None:
                if self.op != None:
                    if self.op == "√":
                        try:
                                                       
                            resultado = str(float(self.num1)**0.5)
                            display.text = resultado                                
                        except:
                            saida.text = "Erro: Reinicie seu Cálculo."
    def igualdade(self, num1, num2):
        display = self.sm.get_screen('calculadora').txt_display  
        saida = self.sm.get_screen('calculadora').txt_saida      
        if self.se_ligada():
            if self.num1 != None:
                if self.op != None:                    
                    if self.num2 != None:
                        if self.op == "+":
                            try:
                                resultado = str(float(self.num1) + float(self.num2))
                                display.text = resultado                                
                            except:
                                saida.text = "Erro: Reinicie seu Cálculo."
                        elif self.op == "-":
                            try:
                                resultado =  str(float(self.num1) - float(self.num2))
                                display.text = resultado                                
                            except:
                                saida.text = "Erro: Reinicie seu Cálculo."
                        elif self.op == "*":
                            try:
                                resultado = str(float(self.num1) * float(self.num2))
                                display.text = resultado                                
                            except:
                                saida.text = "Erro: Reinicie seu Cálculo."
                        elif self.op == "÷":
                            try:
                                if self.num2 != 0:
                                    resultado = str(float(self.num1) / float(self.num2))
                                    display.text = resultado                                    
                            except:
                                print("Impossível dividir por zero.")
                                saida.text = "Erro: Dividir por Zero"
                        elif self.op == "%":
                            display.text = 'porcentagem'
                            saida.text = "Erro: Não implementado."
    def build(self):
        Window.size = (320, 480)
        App.title = "Calculadora Digital"
        self.sm = Sc_Manager()
        self.ligar()
        return self.sm

if __name__ == "__main__":
    Calculadora().run()  