#!/usr/bin/env python3
"""
Sistema de Gerenciamento de Tarefas - Refatorado com SRP
Versão 2.0 - Aplicando Single Responsibility Principle
"""

import sys
import os
from pathlib import Path


def verificar_dependencias():
    """Verify required dependencies"""
    try:
        import colorama
        print("✅ Colorama disponível")
        return True
    except ImportError:
        print("❌ Dependência faltando: colorama")
        print("   Para instalar: pip install colorama")
        return False


def verificar_arquivos():
    """Verify required file structure"""
    script_dir = Path(__file__).parent
    src_dir = script_dir / "src"
    required_dirs = [
        'application',
        'presentation',
        'domain',
        'infrastructure'
    ]
    
    missing = []
    for directory in required_dirs:
        if not (src_dir / directory).exists():
            missing.append(directory)
    
    if missing:
        print("❌ Diretórios do sistema faltando:")
        for file in missing:
            print(f"   - {file}")
        return False
    
    return True


def exibir_info_sistema():
    """Display system information"""
    print("📊 Informações do Sistema:")
    print(f"   🐍 Python: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    print(f"   📁 Diretório: {Path(__file__).parent}")
    print(f"   🏗️ Arquitetura: Clean Architecture com SRP")
    print(f"   🔧 Dependency Injection: Implementado")
    print()


def main():
    try:
        # Initial verifications
        print("🚀 Inicializando Sistema de Gerenciamento de Tarefas v2.0...")
        
        if not verificar_dependencias():
            input("Pressione ENTER para sair...")
            return 1
        
        if not verificar_arquivos():
            input("Pressione ENTER para sair...")
            return 1
        
        # Add src to path for imports
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        
        # Initialize logging and configuration
        from infrastructure.config import get_settings
        from infrastructure.logging_config import setup_logging
        
        settings = get_settings()
        log_file = settings.get_log_file_path()
        setup_logging(
            log_level=settings.logging.level,
            log_file=str(log_file) if log_file else None
        )
        
        # Import after verifications and setup
        from presentation.interface import UserInterface
        
        # Display system info
        exibir_info_sistema()
        
        # Start interface
        print("✅ Todos os componentes carregados com sucesso!")
        print("🎯 Iniciando interface do usuário...\n")
        
        interface = UserInterface()
        interface.run()
        
        return 0
        
    except KeyboardInterrupt:
        print("\n👋 Sistema finalizado pelo usuário.")
        return 0
    except ImportError as e:
        print(f"❌ Erro ao importar módulos: {e}")
        print("💡 Verifique se todos os arquivos estão presentes.")
        input("Pressione ENTER para sair...")
        return 1
    except Exception as e:
        import traceback
        print(f"❌ Erro crítico: {e}")
        print("📊 Traceback completo:")
        traceback.print_exc()
        print("📧 Reporte este erro para suporte técnico.")
        input("Pressione ENTER para sair...")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)