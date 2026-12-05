package exemplos;

public class PedidoService {

    private double taxaEntrega = 15.0;

    // TODO: revisar a regra de desconto aplicada aos clientes antigos.
    public void processarPedido(
            String cliente,
            String endereco,
            String produto,
            int quantidade,
            double preco,
            String formaPagamento,
            boolean entregaExpressa) {

        System.out.println("Iniciando processamento do pedido...");

        if (cliente == null || cliente.isEmpty()) {
            System.out.println("Cliente inválido.");
            return;
        }

        if (endereco == null || endereco.isEmpty()) {
            System.out.println("Endereço inválido.");
            return;
        }

        double subtotal = quantidade * preco;
        double desconto = 0;

        if (quantidade >= 10) {
            desconto = subtotal * 0.10;
        }

        if (formaPagamento.equals("PIX")) {
            desconto += subtotal * 0.05;
        }

        double total = subtotal - desconto;

        if (entregaExpressa) {
            total += taxaEntrega * 2;
        } else {
            total += taxaEntrega;
        }

        System.out.println("Cliente: " + cliente);
        System.out.println("Endereço: " + endereco);
        System.out.println("Produto: " + produto);
        System.out.println("Quantidade: " + quantidade);
        System.out.println("Preço: " + preco);
        System.out.println("Desconto: " + desconto);
        System.out.println("Total: " + total);

        if (total > 500) {
            System.out.println("Pedido de alto valor.");
        }

        if (total > 1000) {
            System.out.println("Necessária confirmação adicional.");
        }

        if (entregaExpressa && quantidade > 5) {
            System.out.println("Verificar disponibilidade de entrega expressa.");
        }

        if (formaPagamento.equals("CARTAO")) {
            System.out.println("Pagamento com cartão selecionado.");
        }

        if (formaPagamento.equals("DINHEIRO")) {
            System.out.println("Pagamento em dinheiro selecionado.");
        }

        if (formaPagamento.equals("PIX")) {
            System.out.println("Pagamento via PIX selecionado.");
        }

        System.out.println("Validando informações do pedido...");
        System.out.println("Verificando estoque...");
        System.out.println("Calculando prazo de entrega...");
        System.out.println("Registrando pedido...");
        System.out.println("Atualizando histórico do cliente...");
        System.out.println("Finalizando processamento...");
    }

    public double calcularFrete(String cidade, String estado, double peso, double distancia, boolean expressa,
            int quantidade, String categoria) {
        return peso * distancia;
    }

}
