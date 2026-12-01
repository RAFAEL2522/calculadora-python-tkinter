import tkinter as tk
import ast
import operator


class Calculadora:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculadora")
        self.root.resizable(False, False)
        self.root.configure(bg="#2B2B2B")

        self.expressao = ""
        self.valor_display = tk.StringVar()

        self.display = tk.Entry(
            self.root,
            width=20,
            font=("Arial", 24),
            justify="right",
            textvariable=self.valor_display,
            state="readonly",
            readonlybackground="#FFFFFF"
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        botoes = [
            ("C", 1, 0, "#f38ba8", "#11111b"),
            ("⌫", 1, 1, "#313244", "#cdd6f4"),
            ("%", 1, 2, "#313244", "#cdd6f4"),
            ("/", 1, 3, "#fab387", "#11111b"),
            ("7", 2, 0, "#24273a", "#cdd6f4"),
            ("8", 2, 1, "#24273a", "#cdd6f4"),
            ("9", 2, 2, "#24273a", "#cdd6f4"),
            ("*", 2, 3, "#fab387", "#11111b"),
            ("4", 3, 0, "#24273a", "#cdd6f4"),
            ("5", 3, 1, "#24273a", "#cdd6f4"),
            ("6", 3, 2, "#24273a", "#cdd6f4"),
            ("-", 3, 3, "#fab387", "#11111b"),
            ("1", 4, 0, "#24273a", "#cdd6f4"),
            ("2", 4, 1, "#24273a", "#cdd6f4"),
            ("3", 4, 2, "#24273a", "#cdd6f4"),
            ("+", 4, 3, "#fab387", "#11111b"),
            ("0", 5, 0, "#24273a", "#cdd6f4", 2),
            (".", 5, 2, "#24273a", "#cdd6f4", 1),
            ("=", 5, 3, "#a6e3a1", "#11111b", 1),
        ]

        for botao_info in botoes:
            texto, linha, coluna, cor_fundo, cor_texto = botao_info[:5]
            tamanho_coluna = botao_info[5] if len(botao_info) == 6 else 1
            botao = tk.Button(
                self.root,
                text=texto,
                width=5,
                height=2,
                font=("Arial", 16),
                bg=cor_fundo,
                fg=cor_texto,
                activebackground=cor_fundo,
                activeforeground=cor_texto,
                command=lambda valor=texto: self.clicar(valor)
            )
            botao.grid(
                row=linha,
                column=coluna,
                columnspan=tamanho_coluna,
                padx=5,
                pady=5,
                sticky="nsew"
            )

    def calcular(self, expressao):
        operadores = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Mod: operator.mod,
            ast.UAdd: operator.pos,
            ast.USub: operator.neg,
        }

        def avaliar(no):
            if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
                return no.value
            if isinstance(no, ast.BinOp) and type(no.op) in operadores:
                return operadores[type(no.op)](avaliar(no.left), avaliar(no.right))
            if isinstance(no, ast.UnaryOp) and type(no.op) in operadores:
                return operadores[type(no.op)](avaliar(no.operand))
            raise ValueError("Expressão inválida")

        return avaliar(ast.parse(expressao, mode="eval").body)

    def clicar(self, valor):
        if valor == "C":
            self.expressao = ""
        elif valor == "⌫":
            self.expressao = self.expressao[:-1]
        elif valor == "%":
            self.expressao += "/100"
        elif valor == "=":
            try:
                resultado = self.calcular(self.expressao)
                self.expressao = str(round(resultado, 10))
            except (ZeroDivisionError, SyntaxError, ValueError):
                self.expressao = "Erro"
        else:
            self.expressao += valor

        self.valor_display.set(self.expressao)


if __name__ == "__main__":
    root = tk.Tk()
    Calculadora(root)
    root.mainloop()


    