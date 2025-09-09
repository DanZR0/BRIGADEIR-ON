document.addEventListener('DOMContentLoaded', () => {

    // --- CÓDIGO DO CARROSSEL ---
    const imagens = [
        'https://www.marajoaraalimentos.com.br/2018/wp-content/uploads/2020/07/349-scaled.jpg',
        'https://docesdangelo.com.br/site/wp-content/uploads/2015/08/ovomaltine.jpg',
        'https://www.estadao.com.br/resizer/v2/OJZYJYMRUFEBDKYTEYE5ED7LME.jpeg?quality=80&auth=524d38b94f29d45d492ef7ef5a001e7a09979635804c8697bad6ad207ad5fe86&width=720&height=410&focal=234,301'
    ];

    const carrosselContainer = document.querySelector('.carrossel-container');
    let indiceAtual = 0;
    let intervalo;

    function carregarImagens() {
        imagens.forEach((src, index) => {
            const img = document.createElement('img');
            img.src = src;
            img.alt = `Imagem de Brigadeiro ${index + 1}`;
            if (index === 0) {
                img.classList.add('ativa');
            }
            carrosselContainer.appendChild(img);
        });
    }

    function proximaImagem() {
        const imagensElementos = document.querySelectorAll('.carrossel-container img');
        imagensElementos[indiceAtual].classList.remove('ativa');
        indiceAtual = (indiceAtual + 1) % imagens.length;
        imagensElementos[indiceAtual].classList.add('ativa');
    }

    function iniciarCarrossel() {
        intervalo = setInterval(proximaImagem, 3000);
    }

    carregarImagens();
    iniciarCarrossel();


    // --- CÓDIGO DO BOTÃO DE CURIOSIDADES (ATUALIZADO PARA USAR API FLASK) ---
    const botao = document.getElementById('botaoCuriosidade');
    const textoCuriosidade = document.getElementById('curiosidade');

    if (botao && textoCuriosidade) {
        botao.addEventListener('click', async () => {
            try {
                botao.disabled = true;
                botao.textContent = 'Carregando...';
                
                const response = await fetch('/api/curiosidades');
                const data = await response.json();
                
                textoCuriosidade.textContent = data.curiosidade;
                
                botao.disabled = false;
                botao.textContent = 'Curiosidade';
            } catch (error) {
                console.error('Erro ao buscar curiosidade:', error);
                textoCuriosidade.textContent = 'Erro ao carregar curiosidade. Tente novamente.';
                botao.disabled = false;
                botao.textContent = 'Curiosidade';
            }
        });
    }

    // --- CÓDIGO DO FORMULÁRIO DE CONTATO ---
    const formularioContato = document.getElementById('formularioContato');
    const mensagemFeedback = document.getElementById('mensagem-feedback');

    if (formularioContato) {
        formularioContato.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const btnEnviar = formularioContato.querySelector('.btn-enviar');
            const formData = new FormData(formularioContato);
            
            try {
                // Desabilitar botão durante o envio
                btnEnviar.disabled = true;
                btnEnviar.textContent = 'Enviando...';
                
                // Limpar mensagem anterior
                mensagemFeedback.className = '';
                mensagemFeedback.style.display = 'none';
                
                const response = await fetch('/contato', {
                    method: 'POST',
                    body: formData
                });
                
                const resultado = await response.json();
                
                if (resultado.status === 'sucesso') {
                    // Sucesso
                    mensagemFeedback.className = 'sucesso';
                    mensagemFeedback.textContent = resultado.mensagem;
                    mensagemFeedback.style.display = 'block';
                    
                    // Limpar formulário
                    formularioContato.reset();
                    
                    // Scroll para a mensagem
                    mensagemFeedback.scrollIntoView({ behavior: 'smooth' });
                } else {
                    // Erro
                    mensagemFeedback.className = 'erro';
                    mensagemFeedback.textContent = resultado.mensagem;
                    mensagemFeedback.style.display = 'block';
                }
                
            } catch (error) {
                console.error('Erro ao enviar formulário:', error);
                mensagemFeedback.className = 'erro';
                mensagemFeedback.textContent = 'Erro ao enviar mensagem. Tente novamente.';
                mensagemFeedback.style.display = 'block';
            } finally {
                // Reabilitar botão
                btnEnviar.disabled = false;
                btnEnviar.textContent = 'Enviar Mensagem';
            }
        });
    }

});