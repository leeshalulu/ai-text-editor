let editor;

document.addEventListener('DOMContentLoaded', function() {
    editor = CodeMirror.fromTextArea(document.getElementById('codeEditor'), {
        mode: 'python',
        theme: 'default',
        lineNumbers: true,
        indentUnit: 4,
        smartIndent: true,
        matchBrackets: true,
        autoCloseBrackets: true,
        extraKeys: {
            "Ctrl-S": function(instance) { saveDocument(); },
            "Ctrl-Q": function(instance) { checkSyntax(); }
        }
    });
    
    editor.setValue(`# Welcome to AI Text Editor\n# Start coding here...\n\ndef hello_world():\n    print("Hello, World!")\n\nhello_world()`);
});

function saveDocument() {
    const filename = document.getElementById('filename').value;
    const content = editor.getValue();
    
    fetch('/api/save', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            filename: filename,
            content: content
        })
    })
    .then(response => response.json())
    .then(data => {
        updateStatus('Document saved successfully');
    })
    .catch(error => {
        updateStatus('Error saving document: ' + error);
    });
}

function checkSyntax() {
    const content = editor.getValue();
    const language = getLanguageFromMode(editor.getMode().name);
    
    fetch('/api/check-syntax', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            code: content,
            language: language
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.valid) {
            updateStatus('Syntax is valid!');
        } else {
            updateStatus('Syntax error: ' + data.message);
        }
    })
    .catch(error => {
        updateStatus('Error checking syntax: ' + error);
    });
}

function getAISuggestions() {
    const content = editor.getValue();
    
    fetch('/api/ai-suggest', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            code: content,
            context: 'code review'
        })
    })
    .then(response => response.json())
    .then(data => {
        const suggestionsDiv = document.getElementById('suggestions');
        suggestionsDiv.innerHTML = '';
        
        data.suggestions.forEach(suggestion => {
            const suggestionDiv = document.createElement('div');
            suggestionDiv.className = 'suggestion';
            suggestionDiv.textContent = suggestion;
            suggestionsDiv.appendChild(suggestionDiv);
        });
        
        updateStatus('AI suggestions loaded');
    })
    .catch(error => {
        updateStatus('Error getting AI suggestions: ' + error);
    });
}

function changeTheme() {
    const theme = document.getElementById('themeSelector').value;
    const themeMap = {
        'default': 'default',
        'monokai': 'monokai',
        'solarized': 'solarized'
    };
    
    editor.setOption('theme', themeMap[theme]);
    document.body.className = 'theme-' + theme;
}

function changeBackgroundColor() {
    const color = document.getElementById('colorPicker').value;
    document.body.style.backgroundColor = color;
}

function getLanguageFromMode(mode) {
    const modeMap = {
        'python': 'python',
        'javascript': 'javascript',
        'clike': 'java'  // For C, C++, Java
    };
    return modeMap[mode] || 'python';
}

function updateStatus(message) {
    document.getElementById('status').textContent = message;
    setTimeout(() => {
        document.getElementById('status').textContent = 'Ready';
    }, 3000);
}
