from flask import Flask, request, jsonify, send_file
import os, json
from werkzeug.utils import secure_filename

from src.repository.DatabaseManager import DatabaseManager
from src.service.pdf_processor import PDFProcessor  # Use ponto para importar do mesmo diretório
from src.service.ocr_processor import OCRProcessor
from src.service.text_filter import TextFilter
from flask_cors import CORS
import io

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:Empbpo%40202@localhost:3306/read_pdf'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app)

# Configure caminhos
#CAMINHO WINDOWS
poppler_path = r"poppler-22.04.0\Library\bin"
#poppler_path = r"/usr/bin"
#CAMINHO WINDOWS
tesseract_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
#tesseract_path = r"/usr/bin/tesseract"
db_manager = DatabaseManager(app)

with app.app_context():
    def cria_banco():
        try:
            db_manager.criar_tabelas()
        except Exception as e:
            print(f"Ocorreu um erro: {e}")


@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Arquivo não inserido"}), 400

    file_type = request.form.get('tipo')
    if not file_type:
        return jsonify({"error": "Tipo do arquivo não definido"}), 400

    # Obtém o parâmetro `palavras_chave` e converte para dicionário
    regex = request.form.get('regex')
    if not regex:
        return jsonify({"error": "regex não definidas"}), 400

    try:
        regex = json.loads(regex)
    except json.JSONDecodeError:
        return jsonify({"error": "Erro ao decodificar regex"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join('uploads', filename)
        print(f"Saving uploaded file to: {file_path}")  # Print para depuração
        file.save(file_path)

        # Processar o PDF
        pdf_processor = PDFProcessor(file_path, poppler_path, tesseract_path)
        images = pdf_processor.convert_pdf_to_images()

        # Processar OCR
        ocr_processor = OCRProcessor(lang="por")
        texto = ocr_processor.process_images(images)

        texto = ''.join(texto)
        text_filter = TextFilter(texto)
        dados_extraidos = text_filter.buscar_informacoes(regex)
        print(dados_extraidos)

        # Definir os caminhos de exportação
        exports_dir = os.path.join(os.getcwd(), 'exports')  # Caminho completo para o diretório de exportação
        if not os.path.exists(exports_dir):
            os.makedirs(exports_dir)  # Crie o diretório se não existir

        csv_file = os.path.join(exports_dir, 'dados_exportados.csv')
        excel_file = os.path.join(exports_dir, 'dados_exportados.xlsx')
        # Exportar para CSV ou Excel
        if file_type.lower() == 'csv':
            csv_content = text_filter.exportar_para_csv(dados_extraidos, csv_file)
            return send_file(
                io.BytesIO(csv_content),
                mimetype='text/csv',
                as_attachment=True,
                download_name='dados_exportados.csv'
            )

        elif file_type.lower() == 'xlsx':
            excel_content = text_filter.exportar_para_excel(dados_extraidos, excel_file)
            return send_file(
                io.BytesIO(excel_content),
                mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                as_attachment=True,
                download_name='dados_exportados.xlsx'
            )

        else:
            return jsonify({"pdf_tratado": dados_extraidos})

    return jsonify({"error": "Invalid file format"}), 400


@app.route('/teste', methods=['GET'])
def teste():
    return jsonify({"message": "A API está funcionando corretamente!"}), 200


def allowed_file(filename):
    """Verifica se o arquivo tem uma extensão permitida."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'pdf'}


if __name__ == '__main__':
    uploads_dir = os.path.join(os.getcwd(), 'uploads')
    exports_dir = os.path.join(os.getcwd(), 'exports')

    if not os.path.exists(uploads_dir):
        os.makedirs(uploads_dir)
    if not os.path.exists(exports_dir):
        os.makedirs(exports_dir)

    app.run(debug=True)
