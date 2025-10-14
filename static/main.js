const arrowAngles = [0, 45, 90, 135, 180, 225, 270, 315];

function createLineSection(lineNumber) {
    return `
        <div class="line-section" data-line="${lineNumber}">
            <div class="line-title">Line ${lineNumber}</div>

            <div class="form-group">
                <label>Left Symbols (comma-separated):</label>
                <input type="text" name="line_${lineNumber}_symbols_left" class="symbol-input"
                       placeholder="e.g., toilet,food,information">
                <div class="symbol-help">Available: ${window.availableSymbols.join(', ')}</div>
            </div>

            <div class="form-group">
                <label>Left Text:</label>
                <input type="text" name="line_${lineNumber}_text_left" placeholder="e.g., Departures">
            </div>

            <div class="form-group">
                <label>Right Symbols (comma-separated):</label>
                <input type="text" name="line_${lineNumber}_symbols_right" class="symbol-input"
                       placeholder="e.g., lift,train">
                <div class="symbol-help">Available: ${window.availableSymbols.join(', ')}</div>
            </div>

            <div class="form-group">
                <label>Right Text:</label>
                <input type="text" name="line_${lineNumber}_text_right" placeholder="e.g., Arrivals">
            </div>

            <div class="arrow-controls">
                <div class="form-group">
                    <div class="checkbox-group">
                        <input type="checkbox" name="line_${lineNumber}_arrow_left_enabled" id="arrow_left_${lineNumber}">
                        <label for="arrow_left_${lineNumber}">Left Arrow</label>
                    </div>
                    <select name="line_${lineNumber}_arrow_left_angle">
                        ${arrowAngles.map(angle => `<option value="${angle}">${angle}°</option>`).join('')}
                    </select>
                </div>

                <div class="form-group">
                    <div class="checkbox-group">
                        <input type="checkbox" name="line_${lineNumber}_arrow_right_enabled" id="arrow_right_${lineNumber}">
                        <label for="arrow_right_${lineNumber}">Right Arrow</label>
                    </div>
                    <select name="line_${lineNumber}_arrow_right_angle">
                        ${arrowAngles.map(angle => `<option value="${angle}">${angle}°</option>`).join('')}
                    </select>
                </div>
            </div>
        </div>
    `;
}

function updateLines() {
    const lineCount = parseInt(document.getElementById('lineCount').value);
    const container = document.getElementById('linesContainer');

    // Save existing form data before regenerating
    const existingData = {};
    const existingInputs = container.querySelectorAll('input, select');
    existingInputs.forEach(input => {
        if (input.type === 'checkbox') {
            existingData[input.name] = input.checked;
        } else {
            existingData[input.name] = input.value;
        }
    });

    // Clear and regenerate the container
    container.innerHTML = '';

    for (let i = 1; i <= lineCount; i++) {
        container.innerHTML += createLineSection(i);
    }

    // Restore the saved data
    Object.keys(existingData).forEach(name => {
        const input = container.querySelector(`[name="${name}"]`);
        if (input) {
            if (input.type === 'checkbox') {
                input.checked = existingData[name];
            } else {
                input.value = existingData[name];
            }
        }
    });

    generateSign();
}

function collectFormData() {
    const form = document.getElementById('signForm');
    const formData = new FormData(form);
    const data = {
        line_count: parseInt(formData.get('lineCount')),
        width: parseInt(formData.get('width')),
        separators: formData.get('separators').split(',').map(s => s.trim()).filter(s => s)
    };

    const lineCount = data.line_count;
    for (let i = 1; i <= lineCount; i++) {
        data[`line_${i}`] = {
            symbols_left: formData.get(`line_${i}_symbols_left`) || '',
            text_left: formData.get(`line_${i}_text_left`) || '',
            symbols_right: formData.get(`line_${i}_symbols_right`) || '',
            text_right: formData.get(`line_${i}_text_right`) || '',
            arrow_left_enabled: formData.has(`line_${i}_arrow_left_enabled`),
            arrow_right_enabled: formData.has(`line_${i}_arrow_right_enabled`),
            arrow_left_angle: parseInt(formData.get(`line_${i}_arrow_left_angle`) || 0),
            arrow_right_angle: parseInt(formData.get(`line_${i}_arrow_right_angle`) || 0)
        };
    }

    return data;
}

function generateSign() {
    const data = collectFormData();
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');
    const image = document.getElementById('signImage');
    const placeholder = document.getElementById('placeholder');

    loading.style.display = 'block';
    error.style.display = 'none';

    fetch('/generate_sign', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        loading.style.display = 'none';

        if (result.success) {
            image.src = result.image_url + '?t=' + new Date().getTime();
            image.style.display = 'block';
            placeholder.style.display = 'none';
        } else {
            error.textContent = 'Error: ' + result.error;
            error.style.display = 'block';
        }
    })
    .catch(err => {
        loading.style.display = 'none';
        error.textContent = 'Network error: ' + err.message;
        error.style.display = 'block';
    });
}

// Initialize the form
document.addEventListener('DOMContentLoaded', function() {
    updateLines();

    // Add event listeners for real-time updates
    document.getElementById('lineCount').addEventListener('change', updateLines);

    // Use delegation for dynamically created elements
    document.addEventListener('input', function(e) {
        if (e.target.closest('#signForm')) {
            generateSign();
        }
    });

    document.addEventListener('change', function(e) {
        if (e.target.closest('#signForm')) {
            generateSign();
        }
    });
});

