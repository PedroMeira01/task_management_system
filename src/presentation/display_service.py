import os
from colorama import init, Fore, Style


class DisplayService:
    """Service responsible solely for display and formatting
    
    Single Responsibility: Handle all UI display logic
    """
    
    def __init__(self):
        # Initialize colorama for Windows
        init()
        self.colors = {
            'title': Fore.CYAN + Style.BRIGHT,
            'subtitle': Fore.CYAN,
            'success': Fore.GREEN + Style.BRIGHT,
            'error': Fore.RED + Style.BRIGHT,
            'warning': Fore.YELLOW + Style.BRIGHT,
            'info': Fore.BLUE,
            'highlight': Fore.MAGENTA + Style.BRIGHT,
            'reset': Style.RESET_ALL
        }
    
    def clear_screen(self) -> None:
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_header(self) -> None:
        """Display application header"""
        print(self.colors['title'] + "=" * 60)
        print("🚀 SISTEMA DE GERENCIAMENTO DE TAREFAS")
        print("    Versão 1.0 - Python Edition")
        print("=" * 60 + self.colors['reset'])
        print()
    
    def show_main_menu(self) -> int:
        """Display main menu and return number of options"""
        print(f"{self.colors['title']}📋 MENU PRINCIPAL{self.colors['reset']}")
        print("─" * 40)
        
        options = [
            ("➕", "Adicionar Nova Tarefa"),
            ("📋", "Listar Todas as Tarefas"),
            ("🔍", "Buscar Tarefas"),
            ("📊", "Filtrar e Ordenar"),
            ("✏️", "Editar Tarefa"),
            ("🗑️", "Remover Tarefa"),
            ("📈", "Relatórios e Estatísticas"),
            ("⚙️", "Configurações"),
            ("🚪", "Sair")
        ]
        
        for i, (emoji, description) in enumerate(options, 1):
            print(f"{i:2}. {emoji} {description}")
        
        print("─" * 40)
        return len(options)
    
    def show_task_creation_menu(self) -> None:
        """Display task creation menu header"""
        self.clear_screen()
        self.show_header()
        print(f"{self.colors['title']}➕ ADICIONAR NOVA TAREFA{self.colors['reset']}\n")
    
    def show_task_list_header(self, title: str = "LISTA DE TAREFAS") -> None:
        """Display task list header"""
        print(f"{self.colors['title']}{title}{self.colors['reset']}")
        print("─" * 80)
    
    def show_search_menu(self) -> None:
        """Display search menu"""
        self.clear_screen()
        self.show_header()
        print(f"{self.colors['title']}🔍 BUSCAR TAREFAS{self.colors['reset']}\n")
        
        print("Tipos de busca:")
        print("1. 🔤 Por título")
        print("2. 🆔 Por ID")
        print("3. 📁 Por categoria")
        print("4. 🔥 Por prioridade")
        print("5. 📊 Por status")
    
    def show_priority_options(self) -> None:
        """Display priority selection options"""
        print(f"\n{self.colors['info']}Prioridades disponíveis:{self.colors['reset']}")
        print("1. 🟢 Baixa")
        print("2. 🟡 Média") 
        print("3. 🔴 Alta")
    
    def show_status_options(self) -> None:
        """Display status selection options"""
        print("1. ⏳ Pendente")
        print("2. 🔄 Em Progresso") 
        print("3. ✅ Concluída")
    
    def show_success_message(self, message: str) -> None:
        """Display success message"""
        print(f"{self.colors['success']}✅ {message}{self.colors['reset']}")
    
    def show_error_message(self, message: str) -> None:
        """Display error message"""
        print(f"{self.colors['error']}❌ {message}{self.colors['reset']}")
    
    def show_warning_message(self, message: str) -> None:
        """Display warning message"""
        print(f"{self.colors['warning']}⚠️ {message}{self.colors['reset']}")
    
    def show_info_message(self, message: str) -> None:
        """Display info message"""
        print(f"{self.colors['info']}ℹ️ {message}{self.colors['reset']}")
    
    def show_status_summary(self, total: int, overdue: int, completed: int) -> None:
        """Display quick status summary"""
        print(f"{self.colors['info']}📊 Status: {total} tarefas | {overdue} vencidas | {completed} concluídas{self.colors['reset']}")
        print()
    
    def show_available_categories(self, categories: list) -> None:
        """Display available categories"""
        if categories:
            print(f"\n{self.colors['info']}Categorias existentes: {', '.join(categories)}{self.colors['reset']}")
    
    def show_table_header(self) -> None:
        """Display task table header"""
        print(f"{'ID':<12} {'Status':<8} {'Pri':<5} {'Categoria':<12} {'Título':<25} {'Vencimento':<12}")
        print("─" * 80)
    
    def show_pause_message(self, message: str = "Pressione ENTER para continuar...") -> None:
        """Display pause message"""
        print(f"\n{self.colors['info']}{message}{self.colors['reset']}")
    
    def format_task_for_display(self, task) -> str:
        """Format a single task for display in list"""
        from domain.enums.status import Status
        
        # Color based on status
        if task.status == Status.COMPLETED:
            color = self.colors['success']
        elif task.is_overdue():
            color = self.colors['error']
        elif task.status.value == "In Progress":
            color = self.colors['info']
        else:
            color = ""
        
        # Format data
        id_short = str(task.id)[:8]  # First 8 characters
        status_emoji = {"Pending": "⏳", "In Progress": "🔄", "Completed": "✅"}[task.status.value]
        priority_emoji = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}[task.priority.value]
        
        due_date = ""
        if task.due_date:
            due_date = task.due_date.strftime('%d/%m/%Y')
            if task.is_overdue():
                due_date = f"🚨{due_date}"
        
        title_truncated = task.title[:23] + "..." if len(task.title) > 25 else task.title
        
        return (f"{color}{id_short:<12} {status_emoji:<8} {priority_emoji:<5} "
                f"{task.category:<12} {title_truncated:<25} {due_date:<12}{self.colors['reset']}")
    
    def show_task_count(self, count: int) -> None:
        """Display total task count"""
        print("─" * 80)
        print(f"Total: {count} tarefa(s)")
    
    def show_goodbye_message(self) -> None:
        """Display goodbye message"""
        print(f"\n{self.colors['success']}👋 Obrigado por usar o Sistema de Tarefas!{self.colors['reset']}")
        print(f"{self.colors['info']}📊 Sistema finalizado.{self.colors['reset']}")