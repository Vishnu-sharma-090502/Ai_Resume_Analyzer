document.addEventListener('DOMContentLoaded', () => {
    
    // File Upload UX interactions
    const fileInput = document.querySelector('.file-input');
    const fileDropArea = document.querySelector('.file-drop-area');
    const fileMsg = document.querySelector('.file-msg');
    const form = document.getElementById('uploadForm');
    const loader = document.getElementById('loader');
    const submitBtn = document.getElementById('analyzeBtn');

    if (fileInput) {
        fileInput.addEventListener('change', () => {
            if (fileInput.files.length > 0) {
                const fileName = fileInput.files[0].name;
                fileMsg.textContent = fileName;
                fileDropArea.classList.add('is-active');
            } else {
                fileMsg.textContent = 'or drag and drop here';
                fileDropArea.classList.remove('is-active');
            }
        });

        // Drag and drop styles
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            fileDropArea.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }

        ['dragenter', 'dragover'].forEach(eventName => {
            fileDropArea.addEventListener(eventName, () => {
                fileDropArea.classList.add('is-active');
            }, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            fileDropArea.addEventListener(eventName, () => {
                fileDropArea.classList.remove('is-active');
            }, false);
        });
    }

    // Form Submission Loader
    if (form) {
        form.addEventListener('submit', (e) => {
            // Basic frontend validation
            if (!fileInput.files.length || !document.getElementById('jd_text').value.trim()) {
                return; // Let native HTML5 validation handle it
            }
            
            submitBtn.style.display = 'none';
            loader.classList.remove('hidden');
        });
    }

    // Dynamic Circular Progress bar calculation on the Result page
    const scoreCircle = document.querySelector('.score-circle');
    if (scoreCircle) {
        const scoreText = document.querySelector('.number').innerText;
        const degree = Math.round((Number(scoreText) / 100) * 360);
        // Apply inline style to render the CSS conic gradient accurately based on score
        scoreCircle.style.background = `conic-gradient(var(--primary-color) ${degree}deg, var(--bg-color) 0deg)`;
    }
});