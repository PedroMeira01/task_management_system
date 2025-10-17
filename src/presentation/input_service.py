class InputService:
    """Service responsible solely for handling user input
    
    Single Responsibility: Validate and process user input
    """
    
    def __init__(self, display_service):
        self.display = display_service
    
    def get_valid_input(self, prompt: str, input_type=str, valid_options=None, allow_empty=False):
        """Get validated input from user"""
        while True:
            try:
                user_input = input(f"{prompt}: ").strip()
                if not user_input and allow_empty:
                    return None
                
                if not user_input and not allow_empty:
                    self.display.show_error_message("A entrada não pode estar vazia!")
                    continue
                
                # Convert to desired type
                if input_type != str:
                    user_input = input_type(user_input)
                
                # Validate options
                if valid_options and user_input not in valid_options:
                    self.display.show_error_message(f"Opção inválida! Escolha entre: {valid_options}")
                    continue
                
                return user_input
                
            except ValueError:
                self.display.show_error_message(f"Por favor, digite um {input_type.__name__} válido!")
            except KeyboardInterrupt:
                self.display.show_warning_message("Operação cancelada pelo usuário.")
                return None
    
    def confirm_action(self, message: str) -> bool:
        """Get confirmation from user"""
        while True:
            try:
                response = input(f"{message} (s/n): ").strip().lower()
                if response in ['s', 'sim', 'y', 'yes']:
                    return True
                elif response in ['n', 'não', 'nao', 'no']:
                    return False
                else:
                    self.display.show_error_message("Por favor, responda 's' para sim ou 'n' para não.")
            except KeyboardInterrupt:
                self.display.show_warning_message("Operação cancelada.")
                return False
    
    def get_menu_choice(self, max_options: int) -> int:
        """Get menu choice from user"""
        return self.get_valid_input(
            "Escolha uma opção", 
            int, 
            list(range(1, max_options + 1))
        )
    
    def get_task_data(self, display_service, available_categories: list = None) -> dict:
        """Collect all task creation data from user"""
        title = self.get_valid_input("Título da tarefa")
        if not title:
            return None
        
        description = self.get_valid_input("Descrição (opcional)", allow_empty=True) or ""
        
        # Show available categories
        if available_categories:
            display_service.show_available_categories(available_categories)
        
        category = self.get_valid_input("Categoria", allow_empty=True) or "Geral"
        
        # Priority selection
        display_service.show_priority_options()
        priority_option = self.get_valid_input("Escolha a prioridade (1-3)", int, [1, 2, 3])
        if priority_option is None:
            return None
        
        # Due date
        due_date = None
        if self.confirm_action("Deseja definir data de vencimento?"):
            try:
                date_str = self.get_valid_input("Data de vencimento (DD/MM/AAAA)")
                if date_str:
                    from datetime import date
                    day, month, year = map(int, date_str.split('/'))
                    due_date = date(year, month, day)
            except ValueError:
                display_service.show_error_message("Data inválida! Tarefa criada sem data de vencimento.")
        
        return {
            'title': title,
            'description': description,
            'category': category,
            'priority_option': priority_option,
            'due_date': due_date
        }
    
    def get_date_input(self, prompt: str):
        """Get a date input from user in DD/MM/YYYY format"""
        date_str = self.get_valid_input(f"{prompt} (ou deixe em branco)", allow_empty=True)
        if not date_str:
            return None
        
        try:
            from datetime import date
            day, month, year = map(int, date_str.split('/'))
            return date(year, month, day)
        except (ValueError, TypeError):
            self.display.show_error_message("Data inválida! Use o formato DD/MM/AAAA")
            return None