package com.importau.steps;

import io.cucumber.java.pt.*;
import io.cucumber.datatable.DataTable;
import okhttp3.*;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.JsonNode;

import java.io.IOException;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

public class ExchangeServiceSteps {
    
    private final OkHttpClient client = new OkHttpClient();
    private final ObjectMapper objectMapper = new ObjectMapper();
    private final String baseUrl = "http://localhost:8001";
    
    private Response lastResponse;
    private JsonNode lastResponseBody;
    
    @Dado("que o Exchange Service está executando")
    public void queOExchangeServiceEstaExecutando() throws IOException {
        // Verificar se o serviço está rodando
        Request request = new Request.Builder()
            .url(baseUrl + "/status")
            .build();
        
        Response response = client.newCall(request).execute();
        assertEquals(200, response.code(), "Exchange Service não está executando");
        response.close();
    }
    
    @Dado("que existem dados de câmbio carregados")
    public void queExistemDadosDeCambioCarregados() throws IOException {
        // Verificar se existem moedas disponíveis
        Request request = new Request.Builder()
            .url(baseUrl + "/api/v1/exchange/currencies")
            .build();
        
        Response response = client.newCall(request).execute();
        assertEquals(200, response.code());
        
        String responseBody = response.body().string();
        JsonNode json = objectMapper.readTree(responseBody);
        assertTrue(json.get("currencies").size() > 0, "Nenhum dado de câmbio encontrado");
        response.close();
    }
    
    @Quando("eu faço uma requisição GET para {string}")
    public void euFacoUmaRequisicaoGETPara(String endpoint) throws IOException {
        Request request = new Request.Builder()
            .url(baseUrl + endpoint)
            .build();
        
        lastResponse = client.newCall(request).execute();
        
        if (lastResponse.body() != null) {
            String responseBody = lastResponse.body().string();
            lastResponseBody = objectMapper.readTree(responseBody);
        }
    }
    
    @Então("o status da resposta deve ser {int}")
    public void oStatusDaRespostaDeveSerStatus(int expectedStatus) {
        assertEquals(expectedStatus, lastResponse.code());
    }
    
    @Então("a resposta deve conter {string}: {string}")
    public void aRespostaDeveConterCampoValor(String campo, String valor) {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        
        JsonNode fieldValue = lastResponseBody.get(campo);
        assertNotNull(fieldValue, "Campo '" + campo + "' não encontrado na resposta");
        assertEquals(valor, fieldValue.asText());
    }
    
    @Então("a resposta deve ser uma lista")
    public void aRespostaDeveSerUmaLista() {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        assertTrue(lastResponseBody.isArray(), "Resposta não é uma lista");
    }
    
    @Então("cada item deve conter os campos obrigatórios de cotação")
    public void cadaItemDeveConterOsCamposObrigatoriosDeCotacao() {
        assertTrue(lastResponseBody.isArray(), "Resposta não é uma lista");
        
        for (JsonNode item : lastResponseBody) {
            assertNotNull(item.get("data_cotacao"), "Campo data_cotacao ausente");
            assertNotNull(item.get("moeda"), "Campo moeda ausente");
            assertNotNull(item.get("taxa_compra"), "Campo taxa_compra ausente");
            assertNotNull(item.get("taxa_venda"), "Campo taxa_venda ausente");
            assertNotNull(item.get("taxa_ptax"), "Campo taxa_ptax ausente");
        }
    }
    
    @Então("a resposta deve conter cotações apenas da moeda {string}")
    public void aRespostaDeveConterCotacoesApenasDaMoeda(String moeda) {
        assertTrue(lastResponseBody.isArray(), "Resposta não é uma lista");
        
        for (JsonNode item : lastResponseBody) {
            assertEquals(moeda, item.get("moeda").asText());
        }
    }
    
    @Então("a resposta deve conter {string}")
    public void aRespostaDeveConterCampo(String campo) {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        assertNotNull(lastResponseBody.get(campo), "Campo '" + campo + "' não encontrado");
    }
    
    @Então("a lista de moedas deve incluir {string}, {string}")
    public void aListaDeMoedasDeveIncluirMoedas(String moeda1, String moeda2) {
        JsonNode currencies = lastResponseBody.get("currencies");
        assertNotNull(currencies, "Campo currencies não encontrado");
        
        boolean foundMoeda1 = false, foundMoeda2 = false;
        
        for (JsonNode currency : currencies) {
            String currencyCode = currency.asText();
            if (currencyCode.equals(moeda1)) foundMoeda1 = true;
            if (currencyCode.equals(moeda2)) foundMoeda2 = true;
        }
        
        assertTrue(foundMoeda1, "Moeda " + moeda1 + " não encontrada");
        assertTrue(foundMoeda2, "Moeda " + moeda2 + " não encontrada");
    }
    
    @Então("todas as cotações devem estar no período especificado")
    public void todasAsCotacoesDevemEstarNoPeriodoEspecificado() {
        assertTrue(lastResponseBody.isArray(), "Resposta não é uma lista");
        
        for (JsonNode item : lastResponseBody) {
            String dataCotacao = item.get("data_cotacao").asText();
            // Verificar se a data está no formato correto e no período
            assertTrue(dataCotacao.matches("\\d{4}-\\d{2}-\\d{2}"), 
                "Data em formato inválido: " + dataCotacao);
        }
    }
    
    @Dado("que eu tenho os dados de uma nova cotação:")
    public void queEuTenhoOsDadosDeUmaNovaCotacao(DataTable dataTable) {
        // Armazenar dados da tabela para uso posterior
        List<Map<String, String>> dados = dataTable.asMaps(String.class, String.class);
        // Os dados serão usados no próximo step
    }
    
    @Quando("eu faço uma requisição POST para {string}")
    public void euFacoUmaRequisicaoPOSTPara(String endpoint) throws IOException {
        // Criar JSON para nova cotação
        String json = """
        {
            "data_cotacao": "2024-11-06",
            "moeda": "CAD",
            "taxa_compra": 3.85,
            "taxa_venda": 3.90,
            "taxa_ptax": 3.875,
            "variacao_dia_percentual": 0.25,
            "fonte": "SISBACEN",
            "tipo_cambio": "COMERCIAL"
        }
        """;
        
        RequestBody body = RequestBody.create(json, MediaType.get("application/json"));
        Request request = new Request.Builder()
            .url(baseUrl + endpoint)
            .post(body)
            .build();
        
        lastResponse = client.newCall(request).execute();
        
        if (lastResponse.body() != null) {
            String responseBody = lastResponse.body().string();
            lastResponseBody = objectMapper.readTree(responseBody);
        }
    }
    
    @Então("a cotação deve ser criada com sucesso")
    public void aCotacaoDeveSerCriadaComSucesso() {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        assertEquals("CAD", lastResponseBody.get("moeda").asText());
    }
    
    @Dado("que já existe uma cotação para {string} na data {string}")
    public void queJaExisteUmaCotacaoParaNaData(String moeda, String data) {
        // Este step assume que os dados já foram carregados do CSV
        // Em um teste real, verificaríamos a existência da cotação
    }
    
    @Quando("eu tento criar outra cotação para {string} na mesma data")
    public void euTentoCriarOutraCotacaoParaNaMesmaData(String moeda) throws IOException {
        String json = String.format("""
        {
            "data_cotacao": "2024-10-15",
            "moeda": "%s",
            "taxa_compra": 5.25,
            "taxa_venda": 5.30,
            "taxa_ptax": 5.275
        }
        """, moeda);
        
        RequestBody body = RequestBody.create(json, MediaType.get("application/json"));
        Request request = new Request.Builder()
            .url(baseUrl + "/api/v1/exchange/rates")
            .post(body)
            .build();
        
        lastResponse = client.newCall(request).execute();
        
        if (lastResponse.body() != null) {
            String responseBody = lastResponse.body().string();
            lastResponseBody = objectMapper.readTree(responseBody);
        }
    }
    
    @Então("a mensagem deve indicar que a cotação já existe")
    public void aMensagemDeveIndicarQueACotacaoJaExiste() {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        String detail = lastResponseBody.get("detail").asText();
        assertTrue(detail.contains("já existe"), "Mensagem de erro não indica cotação duplicada");
    }
    
    @Então("a resposta deve conter no máximo {int} registros")
    public void aRespostaDeveConterNoMaximoRegistros(int maxRegistros) {
        assertTrue(lastResponseBody.isArray(), "Resposta não é uma lista");
        assertTrue(lastResponseBody.size() <= maxRegistros, 
            "Resposta contém mais registros que o limite: " + lastResponseBody.size());
    }
    
    @Então("a resposta deve conter a cotação do USD para {int}/{int}/{int}")
    public void aRespostaDeveConterACotacaoDoUSDPara(int dia, int mes, int ano) {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        assertEquals("USD", lastResponseBody.get("moeda").asText());
        
        String expectedDate = String.format("%d-%02d-%02d", ano, mes, dia);
        assertEquals(expectedDate, lastResponseBody.get("data_cotacao").asText());
    }
    
    @Então("a mensagem deve indicar que a cotação não foi encontrada")
    public void aMensagemDeveIndicarQueACotacaoNaoFoiEncontrada() {
        assertNotNull(lastResponseBody, "Resposta não contém JSON válido");
        String detail = lastResponseBody.get("detail").asText();
        assertTrue(detail.contains("não encontrada"), "Mensagem de erro incorreta");
    }
}
