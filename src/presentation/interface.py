from typing import List, Optional
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from infrastructure.punq_container import ServiceContainer
from infrastructure.usecase_container import UseCaseContainer
from application.usecases.base_input_dto import BaseInputDTO


class UserInterface:
    """Main user interface orchestrator
    
    Single Responsibility: Coordinate user interactions and delegate to specialized services
    """
    
    def __init__(self, database_url: str = "sqlite:///tasks.db"):
        # Initialize service container (still needed for display/input services)
        self.services = ServiceContainer(database_url)
        
        # Initialize Use Case container for business logic
        self.use_cases = UseCaseContainer(database_url)
        
        # Get presentation services from container (only display/input services needed)
        self.display = self.services.get_display_service()
        self.input = self.services.get_input_service()
    
    def run(self) -> None:
        """Main application loop"""
        try:
            while True:
                self._show_main_screen()
                
                max_options = self.display.show_main_menu()
                
                try:
                    choice = self.input.get_menu_choice(max_options)
                    
                    if choice == 1:
                        self._handle_add_task()
                    elif choice == 2:
                        self._handle_list_tasks()
                    elif choice == 3:
                        self._handle_search_tasks()
                    elif choice == 4:
                        self._handle_filter_sort()
                    elif choice == 5:
                        self._handle_edit_task()
                    elif choice == 6:
                        self._handle_delete_task()
                    elif choice == 7:
                        self._handle_reports()
                    elif choice == 8:
                        self._handle_settings()
                    elif choice == 9:
                        if self.input.confirm_action("Deseja realmente sair?"):
                            self.display.show_goodbye_message()
                            break
                
                except KeyboardInterrupt:
                    if self.input.confirm_action("\n⚠️ Deseja realmente sair?"):
                        break
                    
        except Exception as e:
            self.display.show_error_message(f"Erro inesperado: {e}")
            input("Pressione ENTER para continuar...")
    
    def _show_main_screen(self) -> None:
        """Display main screen with header and status"""
        self.display.clear_screen()
        self.display.show_header()
        
        # Show quick status using Use Cases
        list_usecase = self.use_cases.get_list_tasks_usecase()
        all_tasks_result = list_usecase.execute(BaseInputDTO())
        all_tasks = all_tasks_result.tasks if all_tasks_result.success else []
        
        total = len(all_tasks)
        overdue = len([t for t in all_tasks if t.is_overdue()])
        completed = len([t for t in all_tasks if t.status.is_completed()])
        
        self.display.show_status_summary(total, overdue, completed)
    
    def _handle_add_task(self) -> None:
        """Handle adding a new task"""
        self.display.show_task_creation_menu()
        
        # Get available categories using Use Case
        categories_usecase = self.use_cases.get_get_all_categories_usecase()
        categories_result = categories_usecase.execute(BaseInputDTO())
        categories = categories_result.categories if categories_result.success else []
        
        # Get task data from user
        task_data = self.input.get_task_data(self.display, categories)
        if not task_data:
            return
        
        try:
            # Convert priority option to enum
            priority_map = [Priority.LOW, Priority.MEDIUM, Priority.HIGH]
            priority = priority_map[task_data['priority_option'] - 1]
            
            # Create task using Use Case
            from application.usecases.task.dto.input.task_input_dtos import CreateTaskInputDTO
            
            create_input = CreateTaskInputDTO(
                title=task_data['title'],
                description=task_data['description'],
                category=task_data['category'],
                priority=priority,
                due_date=task_data['due_date']
            )
            
            create_usecase = self.use_cases.get_create_task_usecase()
            result = create_usecase.execute(create_input)
            
            if result.success:
                self.display.show_success_message("Tarefa criada com sucesso!")
                print(f"📋 ID da tarefa: {result.task_id}")
            else:
                self.display.show_error_message(f"Erro ao criar tarefa: {result.message}")
        
        except Exception as e:
            self.display.show_error_message(f"Erro ao criar tarefa: {e}")
        
        input()  # Pause
    
    def _handle_list_tasks(self) -> None:
        """Handle listing all tasks"""
        self.display.clear_screen()
        self.display.show_header()
        
        # List tasks using Use Case
        list_usecase = self.use_cases.get_list_tasks_usecase()
        tasks_result = list_usecase.execute(BaseInputDTO())
        tasks = tasks_result.tasks if tasks_result.success else []
        self._display_task_list(tasks, "LISTA DE TAREFAS")
        
        input()  # Pause
    
    def _handle_search_tasks(self) -> None:
        """Handle searching tasks"""
        self.display.show_search_menu()
        
        choice = self.input.get_valid_input("Escolha o tipo de busca (1-5)", int, [1, 2, 3, 4, 5])
        if not choice:
            return
        
        if choice == 1:  # By title
            term = self.input.get_valid_input("Digite parte do título")
            if term:
                # Search by title using Use Case
                from application.usecases.task.dto.input.search_input_dtos import SearchTasksByTitleInputDTO
                
                search_input = SearchTasksByTitleInputDTO(search_term=term)
                search_usecase = self.use_cases.get_search_tasks_by_title_usecase()
                search_result = search_usecase.execute(search_input)
                
                results = search_result.tasks if search_result.success else []
                self._display_task_list(results, f"RESULTADOS PARA '{term}'")
        
        elif choice == 2:  # By ID
            task_id = self.input.get_valid_input("Digite o ID da tarefa")
            if task_id:
                # Get task by ID using Use Case
                from application.usecases.task.dto.input.task_input_dtos import GetTaskInputDTO
                
                get_input = GetTaskInputDTO(task_id=task_id)
                get_usecase = self.use_cases.get_get_task_by_id_usecase()
                get_result = get_usecase.execute(get_input)
                
                results = [get_result.task] if get_result.success and get_result.task else []
                self._display_task_list(results, "TAREFA ENCONTRADA")
        
        elif choice == 3:  # By category
            # Get categories using Use Case
            categories_usecase = self.use_cases.get_get_all_categories_usecase()
            categories_result = categories_usecase.execute(BaseInputDTO())
            categories = categories_result.categories if categories_result.success else []
            
            if categories:
                print(f"Categorias disponíveis: {', '.join(categories)}")
            category = self.input.get_valid_input("Digite a categoria")
            if category:
                # Filter by category using Use Case
                from application.usecases.task.dto.input.search_input_dtos import FilterTasksByCategoryInputDTO
                
                filter_input = FilterTasksByCategoryInputDTO(category=category)
                filter_usecase = self.use_cases.get_filter_tasks_by_category_usecase()
                filter_result = filter_usecase.execute(filter_input)
                
                results = filter_result.tasks if filter_result.success else []
                self._display_task_list(results, f"CATEGORIA '{category}'")
        
        elif choice == 4:  # By priority
            self.display.show_priority_options()
            pri_choice = self.input.get_valid_input("Escolha a prioridade (1-3)", int, [1, 2, 3])
            if pri_choice:
                priorities = [Priority.LOW, Priority.MEDIUM, Priority.HIGH]
                priority = priorities[pri_choice - 1]
                
                # Filter by priority using Use Case
                from application.usecases.task.dto.input.search_input_dtos import FilterTasksByPriorityInputDTO
                
                filter_input = FilterTasksByPriorityInputDTO(priority=priority)
                filter_usecase = self.use_cases.get_filter_tasks_by_priority_usecase()
                filter_result = filter_usecase.execute(filter_input)
                
                results = filter_result.tasks if filter_result.success else []
                self._display_task_list(results, f"PRIORIDADE {priority.value.upper()}")
        
        elif choice == 5:  # By status
            self.display.show_status_options()
            status_choice = self.input.get_valid_input("Escolha o status (1-3)", int, [1, 2, 3])
            if status_choice:
                status_list = [Status.PENDING, Status.IN_PROGRESS, Status.COMPLETED]
                status = status_list[status_choice - 1]
                
                # Filter by status using Use Case
                from application.usecases.task.dto.input.search_input_dtos import FilterTasksByStatusInputDTO
                
                filter_input = FilterTasksByStatusInputDTO(status=status)
                filter_usecase = self.use_cases.get_filter_tasks_by_status_usecase()
                filter_result = filter_usecase.execute(filter_input)
                
                results = filter_result.tasks if filter_result.success else []
                self._display_task_list(results, f"STATUS {status.value.upper()}")
        
        input()  # Pause
    
    def _handle_filter_sort(self) -> None:
        """Handle filtering and sorting"""
        self.display.clear_screen()
        self.display.show_header()
        print(f"{self.display.colors['title']}📊 FILTROS E ORDENAÇÃO{self.display.colors['reset']}\n")
        
        print("Ordenar por:")
        print("1. 📅 Data de criação")
        print("2. 🔤 Título (A-Z)")
        print("3. 🔥 Prioridade")
        print("4. 📁 Categoria")
        print("5. 📅 Data de vencimento")
        
        choice = self.input.get_valid_input("Escolha critério (1-5)", int, [1, 2, 3, 4, 5])
        if not choice:
            return
        
        reverse = self.input.confirm_action("Ordem decrescente?")
        
        # Sort using appropriate Use Case
        if choice == 1:  # Data de criação
            from application.usecases.task.dto.input.search_input_dtos import SortTasksByDateInputDTO
            sort_input = SortTasksByDateInputDTO(reverse=reverse)
            sort_usecase = self.use_cases.get_sort_tasks_by_date_usecase()
            sort_result = sort_usecase.execute(sort_input)
            criterion = "DATA DE CRIAÇÃO"
            
        elif choice == 2:  # Título
            from application.usecases.task.dto.input.search_input_dtos import SortTasksByTitleInputDTO
            sort_input = SortTasksByTitleInputDTO(reverse=reverse)
            sort_usecase = self.use_cases.get_sort_tasks_by_title_usecase()
            sort_result = sort_usecase.execute(sort_input)
            criterion = "TÍTULO"
            
        elif choice == 3:  # Prioridade
            from application.usecases.task.dto.input.search_input_dtos import SortTasksByPriorityInputDTO
            sort_input = SortTasksByPriorityInputDTO(reverse=reverse)
            sort_usecase = self.use_cases.get_sort_tasks_by_priority_usecase()
            sort_result = sort_usecase.execute(sort_input)
            criterion = "PRIORIDADE"
            
        else:
            # Para categoria e data de vencimento, usar listagem simples por enquanto
            list_usecase = self.use_cases.get_list_tasks_usecase()
            sort_result = list_usecase.execute(BaseInputDTO())
            criterion = "PADRÃO"
        
        sorted_tasks = sort_result.tasks if sort_result.success else []
        self._display_task_list(sorted_tasks, f"ORDENADO POR {criterion}")
        
        input()  # Pause
    
    def _handle_edit_task(self) -> None:
        """Handle editing a task"""
        self.display.clear_screen()
        self.display.show_header()
        print(f"{self.display.colors['title']}✏️ EDITAR TAREFA{self.display.colors['reset']}\n")
        
        # List tasks using Use Case
        list_usecase = self.use_cases.get_list_tasks_usecase()
        tasks_result = list_usecase.execute(BaseInputDTO())
        tasks = tasks_result.tasks if tasks_result.success else []
        
        if not tasks:
            self.display.show_warning_message("Nenhuma tarefa para editar.")
            input()
            return
        
        self._display_task_list(tasks, "TAREFAS DISPONÍVEIS")
        
        print(f"\n{self.display.colors['info']}� IDs completos das tarefas:{self.display.colors['reset']}")
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task.id[:8]}... → {task.id}")
        
        print(f"\n{self.display.colors['info']}�💡 Dica: Digite o ID completo ou apenas os primeiros 8 caracteres{self.display.colors['reset']}")
        print(f"{self.display.colors['info']}📋 Exemplo: Para 'ba48df15-f2b8-4d87-963e-ac69c5e07b93', digite 'ba48df15'{self.display.colors['reset']}")
        
        try:
            task_id = input("Digite o ID (completo ou parcial): ").strip()
            if not task_id:
                self.display.show_warning_message("ID não pode estar vazio.")
                input("Pressione ENTER para continuar...")
                return
        except KeyboardInterrupt:
            self.display.show_warning_message("Operação cancelada.")
            return
        
        print(f"🔍 Buscando tarefa com ID: '{task_id}'")
        
        task = self._find_task_by_id(task_id, tasks)
        if not task:
            self.display.show_error_message(f"Tarefa com ID '{task_id}' não encontrada!")
            input("Pressione ENTER para continuar...")
            return
        
        print(f"\n{self.display.colors['info']}Tarefa atual: {task}{self.display.colors['reset']}")
        print(f"{self.display.colors['subtitle']}Deixe em branco para manter o valor atual{self.display.colors['reset']}\n")
        
        # Get updated data from user
        new_title = self.input.get_valid_input(f"Novo título (atual: {task.title})", allow_empty=True)
        if new_title:
            task.title = new_title
        
        new_description = self.input.get_valid_input(f"Nova descrição (atual: {task.description})", allow_empty=True)  
        if new_description:
            task.description = new_description
        
        new_category = self.input.get_valid_input(f"Nova categoria (atual: {task.category})", allow_empty=True)
        if new_category:
            task.category = new_category
        
        # Priority selection
        print(f"\n{self.display.colors['subtitle']}Prioridade atual: {task.priority.value}{self.display.colors['reset']}")
        print("1. Baixa")
        print("2. Média") 
        print("3. Alta")
        print("4. Manter atual")
        
        priority_choice = self.input.get_valid_input("Escolha a prioridade (1-4)", int, [1, 2, 3, 4])
        if priority_choice == 1:
            task.priority = Priority.LOW
        elif priority_choice == 2:
            task.priority = Priority.MEDIUM
        elif priority_choice == 3:
            task.priority = Priority.HIGH
        
        # Status selection
        print(f"\n{self.display.colors['subtitle']}Status atual: {task.status.value}{self.display.colors['reset']}")
        print("1. Pendente")
        print("2. Em Progresso")
        print("3. Concluída")
        print("4. Manter atual")
        
        status_choice = self.input.get_valid_input("Escolha o status (1-4)", int, [1, 2, 3, 4])
        if status_choice == 1:
            task.change_status(Status.PENDING)
        elif status_choice == 2:
            task.change_status(Status.IN_PROGRESS)
        elif status_choice == 3:
            task.change_status(Status.COMPLETED)
        
        # Due date (optional)
        current_due = task.due_date.strftime("%d/%m/%Y") if task.due_date else "Não definida"
        print(f"\n{self.display.colors['subtitle']}Data de vencimento atual: {current_due}{self.display.colors['reset']}")
        new_due_date = self.input.get_date_input("Nova data de vencimento (DD/MM/AAAA ou deixe em branco)")
        if new_due_date:
            task.due_date = new_due_date
        
        # Update task using Use Case
        from application.usecases.task.dto.input.task_input_dtos import UpdateTaskInputDTO
        
        update_input = UpdateTaskInputDTO(
            task_id=task.id,
            title=task.title,
            description=task.description,
            category=task.category,
            priority=task.priority,
            due_date=task.due_date
        )
        
        update_usecase = self.use_cases.get_update_task_usecase()
        update_result = update_usecase.execute(update_input)
        
        if update_result.success:
            self.display.show_success_message("Tarefa atualizada com sucesso!")
        else:
            self.display.show_error_message(f"Erro ao atualizar tarefa: {update_result.message}")
        
        input()  # Pause
    
    def _handle_delete_task(self) -> None:
        """Handle deleting a task"""
        self.display.clear_screen()
        self.display.show_header()
        print(f"{self.display.colors['title']}🗑️ REMOVER TAREFA{self.display.colors['reset']}\n")
        
        # List tasks using Use Case
        list_usecase = self.use_cases.get_list_tasks_usecase()
        tasks_result = list_usecase.execute(BaseInputDTO())
        tasks = tasks_result.tasks if tasks_result.success else []
        
        if not tasks:
            self.display.show_warning_message("Nenhuma tarefa para remover.")
            input()
            return
        
        self._display_task_list(tasks, "TAREFAS DISPONÍVEIS")
        
        print(f"\n{self.display.colors['info']}� IDs completos das tarefas:{self.display.colors['reset']}")
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task.id[:8]}... → {task.id}")
        
        print(f"\n{self.display.colors['info']}�💡 Dica: Digite o ID completo ou apenas os primeiros 8 caracteres{self.display.colors['reset']}")
        print(f"{self.display.colors['info']}📋 Exemplo: Para 'ba48df15-f2b8-4d87-963e-ac69c5e07b93', digite 'ba48df15'{self.display.colors['reset']}")
        
        try:
            task_id = input("Digite o ID (completo ou parcial): ").strip()
            if not task_id:
                self.display.show_warning_message("ID não pode estar vazio.")
                input("Pressione ENTER para continuar...")
                return
        except KeyboardInterrupt:
            self.display.show_warning_message("Operação cancelada.")
            return
        
        print(f"🔍 Buscando tarefa com ID: '{task_id}'")
        
        task = self._find_task_by_id(task_id, tasks)
        if not task:
            self.display.show_error_message(f"Tarefa com ID '{task_id}' não encontrada!")
            input("Pressione ENTER para continuar...")
            return
        
        print(f"\n{self.display.colors['warning']}Tarefa a ser removida: {task}{self.display.colors['reset']}")
        
        if self.input.confirm_action("⚠️ Tem certeza que deseja remover esta tarefa?"):
            # Delete task using Use Case
            from application.usecases.task.dto.input.task_input_dtos import DeleteTaskInputDTO
            
            delete_input = DeleteTaskInputDTO(task_id=task.id)
            delete_usecase = self.use_cases.get_delete_task_usecase()
            delete_result = delete_usecase.execute(delete_input)
            
            if delete_result.success:
                self.display.show_success_message("Tarefa removida com sucesso!")
            else:
                self.display.show_error_message(f"Erro ao remover tarefa: {delete_result.message}")
        
        input()  # Pause
    
    def _handle_reports(self) -> None:
        """Handle reports and statistics"""
        self.display.clear_screen()
        self.display.show_header()
        print(f"{self.display.colors['title']}📈 RELATÓRIOS E ESTATÍSTICAS{self.display.colors['reset']}\n")
        
        # List tasks using Use Case
        list_usecase = self.use_cases.get_list_tasks_usecase()
        tasks_result = list_usecase.execute(BaseInputDTO())
        tasks = tasks_result.tasks if tasks_result.success else []
        
        if not tasks:
            self.display.show_warning_message("Nenhuma tarefa para gerar relatórios.")
            input()
            return
        
        # Show statistics using Use Case
        stats_usecase = self.use_cases.get_generate_statistics_usecase()
        stats_result = stats_usecase.execute(BaseInputDTO())
        
        if stats_result.success:
            print(f"\n📊 ESTATÍSTICAS GERAIS")
            print("─" * 40)
            print(f"Total de tarefas: {stats_result.statistics.total_tasks}")
            print(f"Concluídas: {stats_result.statistics.completed_tasks}")
            print(f"Pendentes: {stats_result.statistics.pending_tasks}")
            print(f"Em progresso: {stats_result.statistics.in_progress_tasks}")
            if hasattr(stats_result.statistics, 'overdue_tasks'):
                print(f"Vencidas: {stats_result.statistics.overdue_tasks}")
        else:
            print(f"⚠️ Erro ao gerar estatísticas: {stats_result.message}")
        
        print(f"\n{self.display.colors['title']}🚨 TAREFAS VENCIDAS{self.display.colors['reset']}")
        print("─" * 40)
        
        # Get overdue tasks using Use Case
        overdue_usecase = self.use_cases.get_get_overdue_tasks_usecase()
        overdue_result = overdue_usecase.execute(BaseInputDTO())
        
        if overdue_result.success and overdue_result.overdue_tasks:
            for task in overdue_result.overdue_tasks:
                days_overdue = (task.due_date - task.due_date).days if task.due_date else 0
                print(f"⚠️  {task.title} - Vencida há {abs(days_overdue)} dias")
        else:
            print("✅ Nenhuma tarefa vencida!")
        
        print(f"\n{self.display.colors['info']}Opções de exportação:{self.display.colors['reset']}")
        print("1. 📄 Exportar Relatório TXT")
        print("2. 📋 Exportar dados JSON")
        print("3. 🧹 Limpar tarefas concluídas")
        print("4. ↩️ Voltar")
        
        choice = self.input.get_valid_input("Escolha uma opção (1-4)", int, [1, 2, 3, 4])
        
        if choice == 1:
            from datetime import datetime
            filename = f"relatorio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            
            # Export as CSV using Use Case
            from application.usecases.task.dto.input.task_input_dtos import ExportTasksToCsvInputDTO
            export_input = ExportTasksToCsvInputDTO(filename=filename)
            export_usecase = self.use_cases.get_export_tasks_to_csv_usecase()
            export_result = export_usecase.execute(export_input)
            
            if export_result.success:
                self.display.show_success_message(f"Relatório exportado: {filename}")
            else:
                self.display.show_error_message(f"Erro ao exportar: {export_result.message}")
        
        elif choice == 2:
            from datetime import datetime
            filename = f"backup_manual_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            
            # Export as JSON using Use Case
            from application.usecases.task.dto.input.task_input_dtos import ExportTasksToJsonInputDTO
            export_input = ExportTasksToJsonInputDTO(filename=filename)
            export_usecase = self.use_cases.get_export_tasks_to_json_usecase()
            export_result = export_usecase.execute(export_input)
            
            if export_result.success:
                self.display.show_success_message(f"Dados exportados: {filename}")
            else:
                self.display.show_error_message(f"Erro ao exportar: {export_result.message}")
        
        elif choice == 3:
            if self.input.confirm_action("⚠️ Remover todas as tarefas concluídas?"):
                # Clear completed tasks using Use Case
                clear_usecase = self.use_cases.get_clear_completed_tasks_usecase()
                clear_result = clear_usecase.execute(BaseInputDTO())
                
                if clear_result.success:
                    self.display.show_success_message(f"{clear_result.removed_count} tarefa(s) removida(s)!")
                else:
                    self.display.show_error_message(f"Erro ao limpar tarefas: {clear_result.message}")
        
        if choice != 4:
            input()  # Pause
    
    def _handle_settings(self) -> None:
        """Handle settings and configuration"""
        # Implementation for settings
        pass  # Simplified for now
    
    def _find_task_by_id(self, task_id: str, tasks: List[Task]) -> Optional[Task]:
        """Find task by exact ID or partial ID match"""
        # First try exact match using Use Case
        from application.usecases.task.dto.input.task_input_dtos import GetTaskInputDTO
        
        get_input = GetTaskInputDTO(task_id=task_id)
        get_usecase = self.use_cases.get_get_task_by_id_usecase()
        get_result = get_usecase.execute(get_input)
        
        if get_result.success and get_result.task:
            return get_result.task
        
        # If no exact match, try partial match
        matching_tasks = []
        for t in tasks:
            if t.id.startswith(task_id):
                matching_tasks.append(t)
        
        if len(matching_tasks) == 1:
            print(f"✅ Encontrada tarefa com ID parcial: {matching_tasks[0].id}")
            return matching_tasks[0]
        elif len(matching_tasks) > 1:
            print(f"⚠️ Múltiplas tarefas encontradas com esse prefixo:")
            for t in matching_tasks:
                print(f"  {t.id[:12]}... - {t.title}")
            return None
        
        return None
    
    def _display_task_list(self, tasks: List[Task], title: str = "LISTA DE TAREFAS") -> None:
        """Display a formatted list of tasks"""
        if not tasks:
            self.display.show_warning_message("Nenhuma tarefa encontrada.")
            return
        
        self.display.show_task_list_header(title)
        self.display.show_table_header()
        
        for task in tasks:
            print(self.display.format_task_for_display(task))
        
        self.display.show_task_count(len(tasks))