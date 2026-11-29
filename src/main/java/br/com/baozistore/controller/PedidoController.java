package br.com.baozistore.controller;

import br.com.baozistore.model.Cliente;
import br.com.baozistore.model.Pedido;
import br.com.baozistore.model.Produto;
import br.com.baozistore.repository.ClienteRepository;
import br.com.baozistore.repository.PedidoRepository;
import br.com.baozistore.repository.ProdutoRepository;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;

/**
 * Corpo esperado no POST:
 * { "cliente": {"id": 1}, "produto": {"id": 1}, "quantidade": 3 }
 */
@RestController
@RequestMapping("/pedidos")
public class PedidoController {

    private final PedidoRepository pedidos;
    private final ClienteRepository clientes;
    private final ProdutoRepository produtos;

    public PedidoController(PedidoRepository pedidos, ClienteRepository clientes, ProdutoRepository produtos) {
        this.pedidos = pedidos;
        this.clientes = clientes;
        this.produtos = produtos;
    }

    @PostMapping
    public ResponseEntity<Pedido> criar(@Valid @RequestBody Pedido pedido) {
        pedido.setId(null);
        preencherReferencias(pedido);
        return ResponseEntity.status(HttpStatus.CREATED).body(pedidos.save(pedido));
    }

    @GetMapping("/{id}")
    public ResponseEntity<Pedido> buscarPorId(@PathVariable Long id) {
        return pedidos.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }

    @GetMapping
    public List<Pedido> listar() {
        return pedidos.findAll();
    }

    @PutMapping("/{id}")
    public ResponseEntity<Pedido> atualizar(@PathVariable Long id, @Valid @RequestBody Pedido dados) {
        return pedidos.findById(id).map(existente -> {
            preencherReferencias(dados);
            existente.setCliente(dados.getCliente());
            existente.setProduto(dados.getProduto());
            existente.setQuantidade(dados.getQuantidade());
            return ResponseEntity.ok(pedidos.save(existente));
        }).orElse(ResponseEntity.notFound().build());
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> apagar(@PathVariable Long id) {
        if (!pedidos.existsById(id)) {
            return ResponseEntity.notFound().build();
        }
        pedidos.deleteById(id);
        return ResponseEntity.noContent().build();
    }

    /** Troca os objetos enviados (so com id) pelos registros reais do banco. */
    private void preencherReferencias(Pedido pedido) {
        Long clienteId = pedido.getCliente().getId();
        Long produtoId = pedido.getProduto().getId();
        if (clienteId == null || produtoId == null) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "Informe cliente.id e produto.id no pedido");
        }
        Cliente cliente = clientes.findById(clienteId).orElseThrow(() ->
                new ResponseStatusException(HttpStatus.NOT_FOUND, "Cliente " + clienteId + " nao encontrado"));
        Produto produto = produtos.findById(produtoId).orElseThrow(() ->
                new ResponseStatusException(HttpStatus.NOT_FOUND, "Produto " + produtoId + " nao encontrado"));
        pedido.setCliente(cliente);
        pedido.setProduto(produto);
    }
}
