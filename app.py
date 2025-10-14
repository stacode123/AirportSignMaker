from flask import Flask, render_template, request, jsonify, send_file
from generators.AirportSignMaker import CreateAirportSign
from spritemapmanagerAirport import spritemapsmall, spritemapbig

app = Flask(__name__)

# Get available symbols for the UI
available_symbols = list(spritemapsmall.keys()) + list(spritemapbig.keys())

@app.route('/')
def main():
    return render_template('main.html')


@app.route('/airport')
def airport_sign():
    return render_template('index.html', symbols=available_symbols)

@app.route('/generate_sign', methods=['POST'])
def generate_sign():
    try:
        data = request.json

        # Extract parameters from the request
        line_count = int(data.get('line_count', 2))
        width = int(data.get('width', 800))
        # Ensure width is in 10-pixel increments
        width = (width // 10) * 10
        separators = [int(x) for x in data.get('separators', []) if x]
        symbols_left = {}
        symbols_right = {}
        text_left = {}
        text_right = {}
        arrows_enabled = {}
        arrows = {}

        # Process each line's data
        for i in range(1, line_count + 1):
            line_data = data.get(f'line_{i}', {})

            # Symbols
            if line_data.get('symbols_left'):
                symbols_left[i] = [s.strip() for s in line_data['symbols_left'].split(',') if s.strip()]
            if line_data.get('symbols_right'):
                symbols_right[i] = [s.strip() for s in line_data['symbols_right'].split(',') if s.strip()]

            # Text
            if line_data.get('text_left'):
                text_left[i] = line_data['text_left']
            if line_data.get('text_right'):
                text_right[i] = line_data['text_right']

            # Arrows
            arrow_left_enabled = line_data.get('arrow_left_enabled', False)
            arrow_right_enabled = line_data.get('arrow_right_enabled', False)
            arrow_left_angle = int(line_data.get('arrow_left_angle', 0))
            arrow_right_angle = int(line_data.get('arrow_right_angle', 0))

            arrows_enabled[i] = [arrow_left_enabled, arrow_right_enabled]
            arrows[i] = [arrow_left_angle, arrow_right_angle]

        # Generate the sign with custom width
        CreateAirportSign(line_count, separators, symbols_left, symbols_right,
                          text_left, text_right, arrows_enabled, arrows, width, 90)

        return jsonify({'success': True, 'image_url': '/get_image'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/get_image')
def get_image():
    return send_file('output.png', mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)
