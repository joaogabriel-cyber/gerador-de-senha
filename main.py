# projeto_senhas.py
import json
import os
import random
import string

class GeradorSenhas:
    def __init__(self):
        self.senhas_geradas = []
        self.arquivo = "senhas_geradas.json"
        self.carregar_senhas()
    
    def carregar_senhas(self):
        """Carrega as senhas do arquivo JSON"""
        if os.path.exists(self.arquivo):
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                self.senhas_geradas = json.load(f)
    
    def salvar_senhas(self):
        """Salva as senhas no arquivo JSON"""
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.senhas_geradas, f, ensure_ascii=False, indent=2)
    
    def gerar_senha(self, comprimento=12, incluir_maiusculas=True, 
                    incluir_minusculas=True, incluir_numeros=True, 
                    incluir_especiais=True):
        """Gera uma senha aleatória"""
        caracteres = ""
        
        if incluir_minusculas:
            caracteres += string.ascii_lowercase
        if incluir_maiusculas:
            caracteres += string.ascii_uppercase
        if incluir_numeros:
            caracteres += string.digits
        if incluir_especiais:
            caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if not caracteres:
            print("❌ Selecione pelo menos um tipo de caractere!")
            return None
        
        senha = ''.join(random.choice(caracteres) for _ in range(comprimento))
        return senha
    
    def avaliar_forca(self, senha):
        """Avalia a força da senha"""
        pontuacao = 0
        
        # Comprimento
        if len(senha) >= 8:
            pontuacao += 1
        if len(senha) >= 12:
            pontuacao += 1
        if len(senha) >= 16:
            pontuacao += 1
        
        # Tipos de caracteres
        if any(c.islower() for c in senha):
            pontuacao += 1
        if any(c.isupper() for c in senha):
            pontuacao += 1
        if any(c.isdigit() for c in senha):
            pontuacao += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in senha):
            pontuacao += 1
        
        # Avaliação
        if pontuacao <= 3:
            return "FRACA", "🔴"
        elif pontuacao <= 5:
            return "MÉDIA", "🟡"
        elif pontuacao <= 7:
            return "FORTE", "🟢"
        else:
            return "MUITO FORTE", "🟣"
    
    def salvar_senha(self, senha, descricao):
        """Salva uma senha gerada"""
        forca, icone = self.avaliar_forca(senha)
        
        registro = {
            'senha': senha,
            'descricao': descricao,
            'forca': forca,
            'comprimento': len(senha)
        }
        
        self.senhas_geradas.append(registro)
        self.salvar_senhas()
        return registro
    
    def listar_senhas(self):
        """Lista todas as senhas salvas"""
        if not self.senhas_geradas:
            print("📭 Nenhuma senha salva.")
            return
        
        print("\n" + "="*60)
        print("🔐 SENHAS SALVAS")
        print("="*60)
        for i, senha in enumerate(self.senhas_geradas, 1):
            forca, icone = self.avaliar_forca(senha['senha'])
            print(f"{i}. {senha['descricao']}")
            print(f"   Senha: {senha['senha']}")
            print(f"   Força: {icone} {forca} | Comprimento: {senha['comprimento']}")
            print("-"*60)

def menu():
    gerador = GeradorSenhas()
    
    while True:
        print("\n" + "="*50)
        print("🔐 GERADOR DE SENHAS")
        print("="*50)
        print("1. Gerar nova senha")
        print("2. Avaliar força de uma senha")
        print("3. Ver senhas salvas")
        print("4. Sair")
        print("="*50)
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            print("\n⚙️ CONFIGURAÇÕES")
            
            try:
                comprimento = int(input("Comprimento da senha (padrão 12): ") or "12")
                
                incluir_maiusculas = input("Incluir maiúsculas? (s/n): ").lower() == 's'
                incluir_minusculas = input("Incluir minúsculas? (s/n): ").lower() == 's'
                incluir_numeros = input("Incluir números? (s/n): ").lower() == 's'
                incluir_especiais = input("Incluir caracteres especiais? (s/n): ").lower() == 's'
                
                senha = gerador.gerar_senha(
                    comprimento, incluir_maiusculas, incluir_minusculas,
                    incluir_numeros, incluir_especiais
                )
                
                if senha:
                    forca, icone = gerador.avaliar_forca(senha)
                    
                    print("\n" + "="*50)
                    print("🔑 SENHA GERADA")
                    print("="*50)
                    print(f"Senha: {senha}")
                    print(f"Força: {icone} {forca}")
                    print(f"Comprimento: {len(senha)}")
                    print("="*50)
                    
                    salvar = input("Deseja salvar esta senha? (s/n): ").lower()
                    if salvar == 's':
                        descricao = input("Descrição (ex: 'Conta Gmail'): ")
                        gerador.salvar_senha(senha, descricao)
                        print("✅ Senha salva!")
            
            except ValueError:
                print("❌ Digite um número válido!")
        
        elif opcao == "2":
            senha = input("Digite a senha para avaliar: ")
            forca, icone = gerador.avaliar_forca(senha)
            
            print("\n" + "="*50)
            print("📊 AVALIAÇÃO DA SENHA")
            print("="*50)
            print(f"Senha: {senha}")
            print(f"Força: {icone} {forca}")
            print(f"Comprimento: {len(senha)}")
            print("="*50)
            
            # Dicas para melhorar
            if forca in ["FRACA", "MÉDIA"]:
                print("\n💡 Dicas para melhorar:")
                if len(senha) < 12:
                    print("- Aumente o comprimento (mínimo 12 caracteres)")
                if not any(c.isupper() for c in senha):
                    print("- Inclua letras maiúsculas")
                if not any(c.isdigit() for c in senha):
                    print("- Inclua números")
                if not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in senha):
                    print("- Inclua caracteres especiais")
        
        elif opcao == "3":
            gerador.listar_senhas()
        
        elif opcao == "4":
            print("👋 Até logo!")
            break
        
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    menu()