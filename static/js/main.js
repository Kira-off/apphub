// --- Поиск приложений ---
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('app-search');
    const searchResults = document.getElementById('search-results');
    const mainAppGrid = document.getElementById('main-app-grid');

    if (searchInput) {
        searchInput.addEventListener('input', async (e) => {
            const query = e.target.value.trim().toLowerCase();
            
            // Если мы на главной странице
            if (mainAppGrid) {
                const cards = mainAppGrid.querySelectorAll('.app-card');
                cards.forEach(card => {
                    const name = card.getAttribute('data-name') || '';
                    const aliases = card.getAttribute('data-aliases') || '';
                    const aliasList = aliases.split(',').map(a => a.trim()).filter(Boolean);
                    if (name.includes(query) || aliasList.some(a => a.includes(query))) {
                        card.style.display = 'flex';
                    } else {
                        card.style.display = 'none';
                    }
                });
            } else {
                // Если мы на странице приложения - показываем выпадающий список
                if (query.length > 0) {
                    try {
                        const response = await fetch(API_APPS_URL);
                        const apps = await response.json();
                        const filtered = apps.filter(app => {
                            const name = app.name.toLowerCase();
                            const aliases = (app.aliases || '').toLowerCase();
                            const aliasList = aliases.split(',').map(a => a.trim()).filter(Boolean);
                            return name.includes(query) || aliasList.some(alias => alias.includes(query));
                        });
                        
                        searchResults.innerHTML = '';
                        if (filtered.length > 0) {
                            function getAppIconHTML(app, size) {
                                if (app.icon_url) {
                                    return `<img src="${app.icon_url}" alt="${app.name}" class="search-suggestion-icon" width="${size}" height="${size}">`;
                                }
                                const isEmoji = app.external_url && app.external_url.startsWith('data:emoji/');
                                if (isEmoji) {
                                    const emoji = app.external_url.replace('data:emoji/', '');
                                    return `<div class="search-suggestion-icon-emoji" style="width:${size}px;height:${size}px;">${emoji}</div>`;
                                }
                                const url = app.external_url || app.embed_url || '';
                                return `<img
                                    src="https://www.google.com/s2/favicons?sz=64&domain_url=${encodeURIComponent(url)}"
                                    alt="${app.name}"
                                    class="search-suggestion-icon"
                                    width="${size}"
                                    height="${size}"
                                >`;
                            }

                            filtered.forEach(app => {
                                const a = document.createElement('a');
                                a.href = `/app/${app.slug}/`;
                                a.className = 'search-item';
                                
                                let iconHtml = getAppIconHTML(app, 28);
                                
                                a.innerHTML = `${iconHtml}<span>${app.name}</span>`;
                                searchResults.appendChild(a);
                            });
                            searchResults.classList.remove('hidden');
                        } else {
                            searchResults.innerHTML = '<div style="padding: 12px 16px; color: var(--text-secondary);">Ничего не найдено</div>';
                            searchResults.classList.remove('hidden');
                        }
                    } catch (error) {
                        console.error('Ошибка поиска:', error);
                    }
                } else {
                    searchResults.classList.add('hidden');
                }
            }
        });

        // Скрыть результаты при клике вне
        document.addEventListener('click', (e) => {
            if (searchResults && !searchInput.contains(e.target) && !searchResults.contains(e.target)) {
                searchResults.classList.add('hidden');
            }
        });
    }

    // --- Запись визита ---
    const path = window.location.pathname;
    const match = path.match(/^\/app\/([a-zA-Z0-9_-]+)\/$/);
    if (match && CSRF_TOKEN) {
        fetch(`/api/app-visited/${match[1]}/`, {
            method: 'POST',
            headers: {
                'X-CSRFToken': CSRF_TOKEN,
                'Content-Type': 'application/json'
            }
        }).catch(console.error);
    }
});

// --- Калькулятор ---
let calcExpression = '';
const calcDisplayElement = document.getElementById('calc-display');

function calcUpdateDisplay() {
    if (calcDisplayElement) {
        calcDisplayElement.innerText = calcExpression || '0';
    }
}

function calcAppend(val) {
    calcExpression += val;
    calcUpdateDisplay();
}

function calcClear() {
    calcExpression = '';
    calcUpdateDisplay();
}

function calcCalculate() {
    try {
        const result = Function('"use strict";return (' + calcExpression + ')')();
        calcExpression = String(result);
        if (calcExpression === 'Infinity' || calcExpression === 'NaN') {
            calcExpression = 'Ошибка';
        }
    } catch (e) {
        calcExpression = 'Ошибка';
    }
    calcUpdateDisplay();
}

// --- Погода ---
async function fetchWeather() {
    const cityInput = document.getElementById('weather-city');
    if (!cityInput) return;
    
    const city = cityInput.value.trim();
    if (!city) return;

    const resultDiv = document.getElementById('weather-result');
    const errorDiv = document.getElementById('weather-error');
    
    try {
        const response = await fetch(`/app/weather/data/?city=${encodeURIComponent(city)}`);
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('w-city').innerText = data.city;
            document.getElementById('w-temp').innerText = Math.round(data.temp) + '°C';
            document.getElementById('w-desc').innerText = data.description;
            document.getElementById('w-icon').src = `http://openweathermap.org/img/wn/${data.icon}@2x.png`;
            document.getElementById('w-feels').innerText = Math.round(data.feels_like) + '°C';
            document.getElementById('w-humidity').innerText = data.humidity;
            document.getElementById('w-wind').innerText = data.wind_speed;
            
            errorDiv.classList.add('hidden');
            resultDiv.classList.remove('hidden');
        } else {
            errorDiv.innerText = data.error || 'Произошла ошибка';
            errorDiv.classList.remove('hidden');
            resultDiv.classList.add('hidden');
        }
    } catch (error) {
        errorDiv.innerText = 'Сетевая ошибка';
        errorDiv.classList.remove('hidden');
        resultDiv.classList.add('hidden');
    }
}
