from entidades.paciente import Paciente
from limite.tela_pacientes import TelaPacientes
from controle.controlador_entidade_abstrata import ControladorEntidadeAbstrata
from exceptions.paciente_nao_encontrado_exception import PacienteNaoEncontrado
from exceptions.cancel_op_exception import CancelOpException

class ControladorPacientes(ControladorEntidadeAbstrata):
    def __init__(self, controlador_sistema):
        super().__init__(controlador_sistema)
        self.__telapacientes = TelaPacientes(controlador_sistema)
        self.__pacientes_db = []

    def adicionar_paciente(self):
        try:
            dados_paciente = self.__telapacientes.pega_dados_paciente()
            nome = dados_paciente["nome"]
            email = dados_paciente["email"]
            idade = int(dados_paciente["idade"])
            cpf = dados_paciente["cpf"]

            try:
                self.busca_paciente(cpf)  # Tenta buscar o filme pelo título
                raise Exception(f"Paciente com cpf '{cpf}' já está cadastrado.")
            except PacienteNaoEncontrado:
                novo_paciente = Paciente(
                    nome,
                    email,
                    idade,
                    cpf
                )

                self.__pacientes_db.append(novo_paciente)
                self.__telapacientes.mostra_mensagem(f"Paciente '{nome}' foi adicionado com sucesso!")

            except CancelOpException:
                pass

        except Exception as e:
            self.__telapacientes.mostra_mensagem(f"Erro: {e}", f"{e}")

    def atualizar_paciente(self):
        #TODO implementar um metodo update na classe DAO abstrata e realizar o update apos atualizar o objeto para o db refletir a nova instancia.
        try:
            self.listar_pacientes()
            cpf = self.__telapacientes.seleciona_paciente()
            paciente = self.busca_paciente(cpf)

            novos_dados = self.__telapacientes.pega_novos_dados_paciente()

            nome = novos_dados["nome"]
            email = novos_dados["email"]
            idade = novos_dados["idade"]

            paciente.nome = novos_dados["nome"]
            paciente.email = novos_dados["email"]
            paciente.idade = novos_dados["idade"]

            # self.__pacientes_DAO.update(paciente)
            self.listar_pacientes()

            self.__telapacientes.mostra_mensagem(f"Paciente com CPF '{cpf}' atualizado com sucesso!")
        except ValueError as ve:
            self.__telapacientes.mostra_mensagem(f"Erro: {ve}")
        except CancelOpException:
            pass

    def busca_paciente(self, cpf):
        pacientes = self.__pacientes_db
        for paciente in pacientes:
            if paciente.cpf == cpf:
                return paciente
        raise PacienteNaoEncontrado(cpf)

    def remover_paciente(self):
        try:
            self.listar_pacientes()
            cpf = self.__telapacientes.seleciona_paciente()
            paciente = self.busca_paciente(cpf)

            self.__pacientes_db.remove(paciente)
            self.__telapacientes.mostra_mensagem(f"Paciente com cpf '{cpf}' foi removido com sucesso.")

        except PacienteNaoEncontrado as e:
            self.__telapacientes.mostra_mensagem(f"Erro: {e}")
        except CancelOpException:
            pass

    def listar_pacientes(self):
        if not self.__pacientes_db:
            self.__telapacientes.mostra_mensagem("Nenhum paciente cadastrado.")

            return

        pacientes_info = [{"nome": paciente.nome, "email": paciente.email, "idade": paciente.idade,
                           "cpf": paciente.cpf}
                          for paciente in self.__pacientes_db]

        self.__telapacientes.listar_pacientes(pacientes_info)

    def abre_tela(self):
        lista_opcoes = {1: self.adicionar_paciente, 2: self.atualizar_paciente, 3: self.remover_paciente, 4: self.listar_pacientes, 0: self.retornar}

        continua = True
        while continua:
            lista_opcoes[self.__telapacientes.tela_opcoes()]()



