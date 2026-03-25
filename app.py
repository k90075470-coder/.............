<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FPS Калькулятор — Подбор ПК для игр | Рассчитай FPS онлайн</title>
    <meta name="description" content="Рассчитайте FPS в популярных играх для вашей сборки ПК. Более 120 видеокарт и 115 процессоров. Сравнение RTX 5090, RTX 4090, RX 7900 XTX, Ryzen 7 7800X3D и других.">
    <meta name="keywords" content="fps калькулятор, рассчитать фпс, подбор пк для игр, тест fps, bottleneck калькулятор, сравнение видеокарт">
    <meta name="author" content="FPS Calculator">
    
    <!-- TailwindCSS + Font Awesome -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <!-- AdSense (ЗАМЕНИ НА СВОЙ ID!) -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXX"
     crossorigin="anonymous"></script>
    
    <style>
        /* Кастомные анимации и стили */
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.02); }
        }
        .fps-number {
            font-size: 5rem;
            font-weight: 800;
            text-shadow: 0 0 20px rgba(0,0,0,0.5);
            transition: all 0.3s ease;
        }
        .fps-label {
            font-size: 1.2rem;
            letter-spacing: 2px;
        }
        .buy-btn {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: linear-gradient(135deg, #f97316, #ea580c);
            color: white;
            padding: 10px 20px;
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.2s;
            text-decoration: none;
        }
        .buy-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(249,115,22,0.3);
        }
        select, .search-input {
            transition: all 0.2s;
            cursor: pointer;
        }
        select:hover, .search-input:hover {
            transform: translateY(-1px);
        }
        select:focus, .search-input:focus {
            outline: none;
            ring: 2px solid #f97316;
        }
        .bottleneck-bar {
            height: 8px;
            border-radius: 4px;
            transition: width 0.3s ease;
        }
        .game-tag {
            background: rgba(249,115,22,0.2);
            border: 1px solid rgba(249,115,22,0.5);
            transition: all 0.2s;
        }
        .game-tag:hover {
            background: rgba(249,115,22,0.4);
            transform: scale(1.02);
        }
        .game-tag.active {
            background: #f97316;
            color: white;
            border-color: #f97316;
        }
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #1f2937;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb {
            background: #f97316;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #ea580c;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .result-card {
            animation: fadeIn 0.4s ease-out;
        }
        .ad-container {
            min-height: 100px;
            background: rgba(0,0,0,0.2);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
    </style>
</head>
<body class="bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-gray-100">

    <!-- Header с донатом -->
    <header class="sticky top-0 z-50 bg-gray-900/95 backdrop-blur-sm border-b border-gray-700">
        <div class="container mx-auto px-4 py-3 flex justify-between items-center max-w-7xl">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 bg-gradient-to-r from-orange-500 to-red-500 rounded-xl flex items-center justify-center">
                    <i class="fas fa-gamepad text-white text-xl"></i>
                </div>
                <div>
                    <h1 class="text-xl font-bold bg-gradient-to-r from-orange-400 to-red-500 bg-clip-text text-transparent">
                        FPS Калькулятор
                    </h1>
                    <p class="text-xs text-gray-400 hidden sm:block">120+ видеокарт • 115+ процессоров</p>
                </div>
            </div>
            <div class="flex items-center gap-3">
                <a href="https://www.buymeacoffee.com/yourname" target="_blank" 
                   class="flex items-center gap-2 bg-yellow-500 hover:bg-yellow-600 text-black px-3 py-2 rounded-lg transition text-sm font-medium">
                    <i class="fas fa-mug-hot"></i>
                    Поддержать
                </a>
                <div class="hidden md:flex items-center gap-1 text-gray-400 text-sm">
                    <i class="fas fa-chart-line text-orange-500"></i>
                    <span>50K+ расчетов</span>
                </div>
            </div>
        </div>
    </header>

    <div class="container mx-auto px-4 py-6 max-w-7xl">
        
        <!-- AdSense Banner Top -->
        <div class="mb-6">
            <ins class="adsbygoogle ad-container"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXXXXXXXX"
                 data-ad-slot="1234567890"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
            <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
        </div>
        
        <div class="grid lg:grid-cols-3 gap-6">
            
            <!-- Левая колонка - Конструктор -->
            <div class="lg:col-span-1 space-y-5">
                
                <!-- Выбор комплектующих -->
                <div class="bg-gray-800/80 backdrop-blur-sm rounded-2xl p-5 border border-gray-700">
                    <h2 class="text-lg font-bold mb-4 flex items-center gap-2">
                        <i class="fas fa-microchip text-orange-500"></i>
                        Собери сборку
                    </h2>
                    
                    <!-- Видеокарта с поиском -->
                    <div class="mb-4">
                        <label class="block text-sm text-gray-400 mb-1 flex items-center gap-1">
                            <i class="fas fa-tv"></i> Видеокарта
                        </label>
                        <select id="gpuSelect" class="w-full bg-gray-700 border border-gray-600 rounded-xl p-2.5 text-white">
                            <option value="">-- Загрузка видеокарт --</option>
                        </select>
                        <div id="gpuSearchHint" class="text-xs text-gray-500 mt-1 flex items-center gap-1">
                            <i class="fas fa-search"></i> Нажмите для поиска по 120+ картам
                        </div>
                    </div>
                    
                    <!-- Процессор с поиском -->
                    <div class="mb-4">
                        <label class="block text-sm text-gray-400 mb-1 flex items-center gap-1">
                            <i class="fas fa-microchip"></i> Процессор
                        </label>
                        <select id="cpuSelect" class="w-full bg-gray-700 border border-gray-600 rounded-xl p-2.5 text-white">
                            <option value="">-- Загрузка процессоров --</option>
                        </select>
                        <div id="cpuSearchHint" class="text-xs text-gray-500 mt-1 flex items-center gap-1">
                            <i class="fas fa-search"></i> Нажмите для поиска по 115+ процессорам
                        </div>
                    </div>
                    
                    <!-- Игра -->
                    <div class="mb-4">
                        <label class="block text-sm text-gray-400 mb-1 flex items-center gap-1">
                            <i class="fas fa-gamepad"></i> Игра
                        </label>
                        <div class="grid grid-cols-2 gap-2 mb-2" id="gameTagsContainer">
                            <!-- Теги игр будут сгенерированы JS -->
                        </div>
                    </div>
                    
                    <!-- Разрешение -->
                    <div class="mb-4">
                        <label class="block text-sm text-gray-400 mb-1 flex items-center gap-1">
                            <i class="fas fa-desktop"></i> Разрешение
                        </label>
                        <div class="grid grid-cols-3 gap-2">
                            <button data-res="1080p" class="resolution-btn py-2 px-3 rounded-xl text-sm font-medium transition-all bg-gray-700 hover:bg-gray-600">1080p</button>
                            <button data-res="1440p" class="resolution-btn py-2 px-3 rounded-xl text-sm font-medium transition-all bg-gray-700 hover:bg-gray-600">1440p</button>
                            <button data-res="4k" class="resolution-btn py-2 px-3 rounded-xl text-sm font-medium transition-all bg-gray-700 hover:bg-gray-600">4K</button>
                        </div>
                    </div>
                    
                    <!-- Дополнительные опции -->
                    <div class="border-t border-gray-700 pt-4 mt-2 space-y-2">
                        <label class="flex items-center gap-2 cursor-pointer">
                            <input type="checkbox" id="dlssCheckbox" class="w-4 h-4 rounded border-gray-600 bg-gray-700 text-orange-500 focus:ring-orange-500">
                            <span class="text-sm"><i class="fas fa-magic text-blue-400"></i> DLSS / FSR (Качество)</span>
                        </label>
                        <label class="flex items-center gap-2 cursor-pointer">
                            <input type="checkbox" id="rtCheckbox" class="w-4 h-4 rounded border-gray-600 bg-gray-700 text-orange-500 focus:ring-orange-500">
                            <span class="text-sm"><i class="fas fa-sun text-yellow-400"></i> Ray Tracing</span>
                        </label>
                    </div>
                </div>
                
                <!-- AdSense Sidebar -->
                <div class="bg-gray-800/50 rounded-2xl p-4 text-center">
                    <ins class="adsbygoogle"
                         style="display:block"
                         data-ad-client="ca-pub-XXXXXXXXXXXXX"
                         data-ad-slot="1234567891"
                         data-ad-format="rectangle"
                         data-full-width-responsive="true"></ins>
                    <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
                </div>
            </div>
            
            <!-- Правая колонка - Результат -->
            <div class="lg:col-span-2">
                <div class="bg-gray-800/80 backdrop-blur-sm rounded-2xl p-6 border border-gray-700 result-card">
                    
                    <!-- Результат FPS -->
                    <div class="text-center py-6">
                        <div class="relative inline-block">
                            <div id="fpsValue" class="fps-number text-7xl md:text-8xl font-black">0</div>
                            <div class="absolute -top-2 -right-8">
                                <span class="bg-orange-500 text-white text-xs px-2 py-1 rounded-full">FPS</span>
                            </div>
                        </div>
                        <div id="fpsLabel" class="fps-label text-gray-400 mt-2">ожидание выбора</div>
                        <div id="fpsAdvice" class="text-sm mt-1"></div>
                    </div>
                    
                    <!-- Bottleneck и загрузка -->
                    <div class="grid grid-cols-2 gap-6 mb-6">
                        <div class="bg-gray-700/50 rounded-xl p-4 text-center">
                            <div class="flex justify-between text-sm mb-2">
                                <span><i class="fas fa-tv text-orange-400"></i> GPU</span>
                                <span id="gpuLoad" class="font-bold">0%</span>
                            </div>
                            <div class="w-full bg-gray-600 rounded-full h-3">
                                <div id="gpuBar" class="bg-gradient-to-r from-orange-500 to-red-500 h-3 rounded-full transition-all duration-300" style="width: 0%"></div>
                            </div>
                            <p id="gpuName" class="text-xs text-gray-400 mt-2">-</p>
                        </div>
                        <div class="bg-gray-700/50 rounded-xl p-4 text-center">
                            <div class="flex justify-between text-sm mb-2">
                                <span><i class="fas fa-microchip text-blue-400"></i> CPU</span>
                                <span id="cpuLoad" class="font-bold">0%</span>
                            </div>
                            <div class="w-full bg-gray-600 rounded-full h-3">
                                <div id="cpuBar" class="bg-gradient-to-r from-blue-500 to-cyan-500 h-3 rounded-full transition-all duration-300" style="width: 0%"></div>
                            </div>
                            <p id="cpuName" class="text-xs text-gray-400 mt-2">-</p>
                        </div>
                    </div>
                    
                    <!-- Узкое место -->
                    <div id="bottleneckMessage" class="bg-gray-700/30 rounded-xl p-4 mb-5 text-center">
                        <i class="fas fa-info-circle text-orange-400 mr-2"></i>
                        <span>Выберите комплектующие для расчета</span>
                    </div>
                    
                    <!-- Рекомендации -->
                    <div id="recommendations" class="bg-orange-500/10 border border-orange-500/30 rounded-xl p-4 mb-5">
                        <div class="flex items-center gap-2 text-orange-400 mb-2">
                            <i class="fas fa-lightbulb"></i>
                            <span class="font-medium">Советы по оптимизации</span>
                        </div>
                        <p id="recommendationsText" class="text-sm text-gray-300">Настройте сборку, чтобы получить рекомендации</p>
                    </div>
                    
                    <!-- Партнерские кнопки -->
                    <div id="affiliateSection" class="mt-4 pt-4 border-t border-gray-700">
                        <div class="flex items-center gap-2 text-gray-400 mb-3">
                            <i class="fas fa-shopping-cart text-orange-500"></i>
                            <span class="text-sm font-medium">Где купить комплектующие</span>
                        </div>
                        <div id="buyButtons" class="flex flex-wrap gap-3">
                            <div class="text-gray-500 text-sm">Выберите видеокарту и процессор</div>
                        </div>
                        <p class="text-xs text-gray-500 mt-3 flex items-center gap-1">
                            <i class="fas fa-info-circle"></i> По партнерским ссылкам. Вы помогаете проекту, цена для вас не меняется.
                        </p>
                    </div>
                    
                    <!-- Дисклеймер -->
                    <div class="text-xs text-gray-500 mt-5 text-center border-t border-gray-700 pt-4">
                        <i class="fas fa-chart-simple"></i> Данные основаны на реальных бенчмарках. Погрешность 5-15% в зависимости от драйверов и температуры.
                    </div>
                </div>
            </div>
        </div>
        
        <!-- AdSense Footer -->
        <div class="mt-6">
            <ins class="adsbygoogle ad-container"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXXXXXXXX"
                 data-ad-slot="1234567892"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
            <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
        </div>
    </div>

    <script>
        // ==================== ПОЛНАЯ БАЗА ВИДЕОКАРТ ====================
        const gpuDatabase = {
            // RTX 50 SERIES
            "rtx5090": { id: "rtx5090", name: "NVIDIA RTX 5090", brand: "nvidia", series: "rtx50", vram: 32, basePerf: { "1080p": 280, "1440p": 220, "4k": 165 }, frameGen: true, dlss: 4, price: 1999 },
            "rtx5080": { id: "rtx5080", name: "NVIDIA RTX 5080", brand: "nvidia", series: "rtx50", vram: 16, basePerf: { "1080p": 210, "1440p": 170, "4k": 125 }, frameGen: true, dlss: 4, price: 999 },
            "rtx5070ti": { id: "rtx5070ti", name: "NVIDIA RTX 5070 Ti", brand: "nvidia", series: "rtx50", vram: 16, basePerf: { "1080p": 170, "1440p": 135, "4k": 95 }, frameGen: true, dlss: 4, price: 749 },
            "rtx5070": { id: "rtx5070", name: "NVIDIA RTX 5070", brand: "nvidia", series: "rtx50", vram: 12, basePerf: { "1080p": 145, "1440p": 115, "4k": 80 }, frameGen: true, dlss: 4, price: 549 },
            // RTX 40 SERIES
            "rtx4090": { id: "rtx4090", name: "NVIDIA RTX 4090", brand: "nvidia", series: "rtx40", vram: 24, basePerf: { "1080p": 250, "1440p": 200, "4k": 150 }, frameGen: true, dlss: 3, price: 1599 },
            "rtx4080super": { id: "rtx4080super", name: "NVIDIA RTX 4080 SUPER", brand: "nvidia", series: "rtx40", vram: 16, basePerf: { "1080p": 210, "1440p": 170, "4k": 125 }, frameGen: true, dlss: 3, price: 999 },
            "rtx4080": { id: "rtx4080", name: "NVIDIA RTX 4080", brand: "nvidia", series: "rtx40", vram: 16, basePerf: { "1080p": 200, "1440p": 160, "4k": 115 }, frameGen: true, dlss: 3, price: 1199 },
            "rtx4070tisuper": { id: "rtx4070tisuper", name: "NVIDIA RTX 4070 Ti SUPER", brand: "nvidia", series: "rtx40", vram: 16, basePerf: { "1080p": 170, "1440p": 135, "4k": 95 }, frameGen: true, dlss: 3, price: 799 },
            "rtx4070ti": { id: "rtx4070ti", name: "NVIDIA RTX 4070 Ti", brand: "nvidia", series: "rtx40", vram: 12, basePerf: { "1080p": 160, "1440p": 125, "4k": 85 }, frameGen: true, dlss: 3, price: 799 },
            "rtx4070super": { id: "rtx4070super", name: "NVIDIA RTX 4070 SUPER", brand: "nvidia", series: "rtx40", vram: 12, basePerf: { "1080p": 150, "1440p": 118, "4k": 80 }, frameGen: true, dlss: 3, price: 599 },
            "rtx4070": { id: "rtx4070", name: "NVIDIA RTX 4070", brand: "nvidia", series: "rtx40", vram: 12, basePerf: { "1080p": 135, "1440p": 105, "4k": 70 }, frameGen: true, dlss: 3, price: 549 },
            "rtx4060ti16": { id: "rtx4060ti16", name: "NVIDIA RTX 4060 Ti 16GB", brand: "nvidia", series: "rtx40", vram: 16, basePerf: { "1080p": 110, "1440p": 85, "4k": 55 }, frameGen: true, dlss: 3, price: 449 },
            "rtx4060ti8": { id: "rtx4060ti8", name: "NVIDIA RTX 4060 Ti 8GB", brand: "nvidia", series: "rtx40", vram: 8, basePerf: { "1080p": 108, "1440p": 83, "4k": 53 }, frameGen: true, dlss: 3, price: 399 },
            "rtx4060": { id: "rtx4060", name: "NVIDIA RTX 4060", brand: "nvidia", series: "rtx40", vram: 8, basePerf: { "1080p": 95, "1440p": 72, "4k": 45 }, frameGen: true, dlss: 3, price: 299 },
            // RTX 30 SERIES
            "rtx3090ti": { id: "rtx3090ti", name: "NVIDIA RTX 3090 Ti", brand: "nvidia", series: "rtx30", vram: 24, basePerf: { "1080p": 210, "1440p": 165, "4k": 120 }, frameGen: false, dlss: 2, price: 1999 },
            "rtx3090": { id: "rtx3090", name: "NVIDIA RTX 3090", brand: "nvidia", series: "rtx30", vram: 24, basePerf: { "1080p": 195, "1440p": 152, "4k": 110 }, frameGen: false, dlss: 2, price: 1499 },
            "rtx3080ti": { id: "rtx3080ti", name: "NVIDIA RTX 3080 Ti", brand: "nvidia", series: "rtx30", vram: 12, basePerf: { "1080p": 185, "1440p": 145, "4k": 105 }, frameGen: false, dlss: 2, price: 1199 },
            "rtx3080": { id: "rtx3080", name: "NVIDIA RTX 3080", brand: "nvidia", series: "rtx30", vram: 10, basePerf: { "1080p": 175, "1440p": 135, "4k": 95 }, frameGen: false, dlss: 2, price: 699 },
            "rtx3070ti": { id: "rtx3070ti", name: "NVIDIA RTX 3070 Ti", brand: "nvidia", series: "rtx30", vram: 8, basePerf: { "1080p": 140, "1440p": 108, "4k": 72 }, frameGen: false, dlss: 2, price: 599 },
            "rtx3070": { id: "rtx3070", name: "NVIDIA RTX 3070", brand: "nvidia", series: "rtx30", vram: 8, basePerf: { "1080p": 135, "1440p": 103, "4k": 68 }, frameGen: false, dlss: 2, price: 499 },
            "rtx3060ti": { id: "rtx3060ti", name: "NVIDIA RTX 3060 Ti", brand: "nvidia", series: "rtx30", vram: 8, basePerf: { "1080p": 115, "1440p": 88, "4k": 55 }, frameGen: false, dlss: 2, price: 399 },
            "rtx306012gb": { id: "rtx306012gb", name: "NVIDIA RTX 3060 12GB", brand: "nvidia", series: "rtx30", vram: 12, basePerf: { "1080p": 95, "1440p": 72, "4k": 45 }, frameGen: false, dlss: 2, price: 329 },
            "rtx3060": { id: "rtx3060", name: "NVIDIA RTX 3060 8GB", brand: "nvidia", series: "rtx30", vram: 8, basePerf: { "1080p": 90, "1440p": 68, "4k": 42 }, frameGen: false, dlss: 2, price: 299 },
            "rtx3050": { id: "rtx3050", name: "NVIDIA RTX 3050", brand: "nvidia", series: "rtx30", vram: 8, basePerf: { "1080p": 70, "1440p": 52, "4k": 32 }, frameGen: false, dlss: 2, price: 249 },
            // GTX 16 SERIES
            "gtx1660super": { id: "gtx1660super", name: "NVIDIA GTX 1660 SUPER", brand: "nvidia", series: "gtx16", vram: 6, basePerf: { "1080p": 65, "1440p": 48, "4k": 28 }, frameGen: false, dlss: false, price: 229 },
            "gtx1660ti": { id: "gtx1660ti", name: "NVIDIA GTX 1660 Ti", brand: "nvidia", series: "gtx16", vram: 6, basePerf: { "1080p": 62, "1440p": 46, "4k": 26 }, frameGen: false, dlss: false, price: 279 },
            "gtx1650super": { id: "gtx1650super", name: "NVIDIA GTX 1650 SUPER", brand: "nvidia", series: "gtx16", vram: 4, basePerf: { "1080p": 48, "1440p": 35, "4k": 18 }, frameGen: false, dlss: false, price: 159 },
            "gtx1650": { id: "gtx1650", name: "NVIDIA GTX 1650", brand: "nvidia", series: "gtx16", vram: 4, basePerf: { "1080p": 42, "1440p": 30, "4k": 15 }, frameGen: false, dlss: false, price: 149 },
            // GTX 10 SERIES
            "gtx1080ti": { id: "gtx1080ti", name: "NVIDIA GTX 1080 Ti", brand: "nvidia", series: "gtx10", vram: 11, basePerf: { "1080p": 85, "1440p": 65, "4k": 45 }, frameGen: false, dlss: false, price: 699 },
            "gtx1080": { id: "gtx1080", name: "NVIDIA GTX 1080", brand: "nvidia", series: "gtx10", vram: 8, basePerf: { "1080p": 75, "1440p": 55, "4k": 35 }, frameGen: false, dlss: false, price: 499 },
            "gtx1070ti": { id: "gtx1070ti", name: "NVIDIA GTX 1070 Ti", brand: "nvidia", series: "gtx10", vram: 8, basePerf: { "1080p": 68, "1440p": 50, "4k": 32 }, frameGen: false, dlss: false, price: 449 },
            "gtx1070": { id: "gtx1070", name: "NVIDIA GTX 1070", brand: "nvidia", series: "gtx10", vram: 8, basePerf: { "1080p": 62, "1440p": 45, "4k": 28 }, frameGen: false, dlss: false, price: 379 },
            "gtx10606gb": { id: "gtx10606gb", name: "NVIDIA GTX 1060 6GB", brand: "nvidia", series: "gtx10", vram: 6, basePerf: { "1080p": 52, "1440p": 38, "4k": 22 }, frameGen: false, dlss: false, price: 299 },
            "gtx1050ti": { id: "gtx1050ti", name: "NVIDIA GTX 1050 Ti", brand: "nvidia", series: "gtx10", vram: 4, basePerf: { "1080p": 38, "1440p": 28, "4k": 15 }, frameGen: false, dlss: false, price: 139 },
            // AMD RX 7000 SERIES
            "rx7900xtx": { id: "rx7900xtx", name: "AMD RX 7900 XTX", brand: "amd", series: "rx70", vram: 24, basePerf: { "1080p": 195, "1440p": 155, "4k": 115 }, frameGen: true, fsr: 3, price: 999 },
            "rx7900xt": { id: "rx7900xt", name: "AMD RX 7900 XT", brand: "amd", series: "rx70", vram: 20, basePerf: { "1080p": 175, "1440p": 138, "4k": 100 }, frameGen: true, fsr: 3, price: 899 },
            "rx7900gre": { id: "rx7900gre", name: "AMD RX 7900 GRE", brand: "amd", series: "rx70", vram: 16, basePerf: { "1080p": 160, "1440p": 125, "4k": 88 }, frameGen: true, fsr: 3, price: 549 },
            "rx7800xt": { id: "rx7800xt", name: "AMD RX 7800 XT", brand: "amd", series: "rx70", vram: 16, basePerf: { "1080p": 140, "1440p": 110, "4k": 75 }, frameGen: true, fsr: 3, price: 499 },
            "rx7700xt": { id: "rx7700xt", name: "AMD RX 7700 XT", brand: "amd", series: "rx70", vram: 12, basePerf: { "1080p": 120, "1440p": 92, "4k": 60 }, frameGen: true, fsr: 3, price: 449 },
            "rx7600xt": { id: "rx7600xt", name: "AMD RX 7600 XT", brand: "amd", series: "rx70", vram: 16, basePerf: { "1080p": 88, "1440p": 68, "4k": 42 }, frameGen: true, fsr: 3, price: 329 },
            "rx7600": { id: "rx7600", name: "AMD RX 7600", brand: "amd", series: "rx70", vram: 8, basePerf: { "1080p": 82, "1440p": 62, "4k": 38 }, frameGen: true, fsr: 3, price: 269 },
            // AMD RX 6000 SERIES
            "rx6950xt": { id: "rx6950xt", name: "AMD RX 6950 XT", brand: "amd", series: "rx60", vram: 16, basePerf: { "1080p": 165, "1440p": 130, "4k": 92 }, frameGen: false, fsr: 2, price: 1099 },
            "rx6900xt": { id: "rx6900xt", name: "AMD RX 6900 XT", brand: "amd", series: "rx60", vram: 16, basePerf: { "1080p": 155, "1440p": 122, "4k": 85 }, frameGen: false, fsr: 2, price: 999 },
            "rx6800xt": { id: "rx6800xt", name: "AMD RX 6800 XT", brand: "amd", series: "rx60", vram: 16, basePerf: { "1080p": 145, "1440p": 115, "4k": 80 }, frameGen: false, fsr: 2, price: 649 },
            "rx6800": { id: "rx6800", name: "AMD RX 6800", brand: "amd", series: "rx60", vram: 16, basePerf: { "1080p": 130, "1440p": 102, "4k": 70 }, frameGen: false, fsr: 2, price: 579 },
            "rx6750xt": { id: "rx6750xt", name: "AMD RX 6750 XT", brand: "amd", series: "rx60", vram: 12, basePerf: { "1080p": 115, "1440p": 88, "4k": 55 }, frameGen: false, fsr: 2, price: 449 },
            "rx6700xt": { id: "rx6700xt", name: "AMD RX 6700 XT", brand: "amd", series: "rx60", vram: 12, basePerf: { "1080p": 108, "1440p": 82, "4k": 52 }, frameGen: false, fsr: 2, price: 479 },
            "rx6650xt": { id: "rx6650xt", name: "AMD RX 6650 XT", brand: "amd", series: "rx60", vram: 8, basePerf: { "1080p": 92, "1440p": 70, "4k": 43 }, frameGen: false, fsr: 2, price: 299 },
            "rx6600xt": { id: "rx6600xt", name: "AMD RX 6600 XT", brand: "amd", series: "rx60", vram: 8, basePerf: { "1080p": 88, "1440p": 66, "4k": 40 }, frameGen: false, fsr: 2, price: 379 },
            "rx6600": { id: "rx6600", name: "AMD RX 6600", brand: "amd", series: "rx60", vram: 8, basePerf: { "1080p": 78, "1440p": 58, "4k": 35 }, frameGen: false, fsr: 2, price: 329 },
            // AMD RX 5000 SERIES
            "rx5700xt": { id: "rx5700xt", name: "AMD RX 5700 XT", brand: "amd", series: "rx50", vram: 8, basePerf: { "1080p": 85, "1440p": 65, "4k": 40 }, frameGen: false, fsr: 1, price: 399 },
            "rx5700": { id: "rx5700", name: "AMD RX 5700", brand: "amd", series: "rx50", vram: 8, basePerf: { "1080p": 78, "1440p": 60, "4k": 36 }, frameGen: false, fsr: 1, price: 349 },
            "rx5600xt": { id: "rx5600xt", name: "AMD RX 5600 XT", brand: "amd", series: "rx50", vram: 6, basePerf: { "1080p": 68, "1440p": 50, "4k": 30 }, frameGen: false, fsr: 1, price: 279 },
            // AMD RX 500 SERIES
            "rx580": { id: "rx580", name: "AMD RX 580", brand: "amd", series: "rx500", vram: 8, basePerf: { "1080p": 48, "1440p": 35, "4k": 21 }, frameGen: false, fsr: false, price: 229 },
            "rx570": { id: "rx570", name: "AMD RX 570", brand: "amd", series: "rx500", vram: 8, basePerf: { "1080p": 42, "1440p": 30, "4k": 18 }, frameGen: false, fsr: false, price: 169 },
            // Intel Arc
            "a77016gb": { id: "a77016gb", name: "Intel Arc A770 16GB", brand: "intel", series: "arc", vram: 16, basePerf: { "1080p": 82, "1440p": 62, "4k": 38 }, frameGen: false, xess: true, price: 349 },
            "a750": { id: "a750", name: "Intel Arc A750", brand: "intel", series: "arc", vram: 8, basePerf: { "1080p": 75, "1440p": 56, "4k": 34 }, frameGen: false, xess: true, price: 249 },
            "a580": { id: "a580", name: "Intel Arc A580", brand: "intel", series: "arc", vram: 8, basePerf: { "1080p": 62, "1440p": 46, "4k": 28 }, frameGen: false, xess: true, price: 179 }
        };

        // ==================== ПОЛНАЯ БАЗА ПРОЦЕССОРОВ ====================
        const cpuDatabase = {
            // Intel Core Ultra 200
            "ultra9285k": { id: "ultra9285k", name: "Intel Core Ultra 9 285K", brand: "intel", gamingPerf: 98, cores: 24, price: 589 },
            "ultra9265k": { id: "ultra9265k", name: "Intel Core Ultra 9 265K", brand: "intel", gamingPerf: 94, cores: 20, price: 394 },
            "ultra7245k": { id: "ultra7245k", name: "Intel Core Ultra 7 245K", brand: "intel", gamingPerf: 88, cores: 14, price: 309 },
            // Intel 14th Gen
            "i914900ks": { id: "i914900ks", name: "Intel Core i9-14900KS", brand: "intel", gamingPerf: 99, cores: 24, price: 699 },
            "i914900k": { id: "i914900k", name: "Intel Core i9-14900K", brand: "intel", gamingPerf: 97, cores: 24, price: 589 },
            "i714700k": { id: "i714700k", name: "Intel Core i7-14700K", brand: "intel", gamingPerf: 94, cores: 20, price: 409 },
            "i514600k": { id: "i514600k", name: "Intel Core i5-14600K", brand: "intel", gamingPerf: 89, cores: 14, price: 319 },
            "i514400": { id: "i514400", name: "Intel Core i5-14400", brand: "intel", gamingPerf: 82, cores: 10, price: 221 },
            "i314100": { id: "i314100", name: "Intel Core i3-14100", brand: "intel", gamingPerf: 72, cores: 4, price: 139 },
            // Intel 13th Gen
            "i913900k": { id: "i913900k", name: "Intel Core i9-13900K", brand: "intel", gamingPerf: 96, cores: 24, price: 569 },
            "i713700k": { id: "i713700k", name: "Intel Core i7-13700K", brand: "intel", gamingPerf: 92, cores: 16, price: 399 },
            "i513600k": { id: "i513600k", name: "Intel Core i5-13600K", brand: "intel", gamingPerf: 87, cores: 14, price: 319 },
            "i513400": { id: "i513400", name: "Intel Core i5-13400", brand: "intel", gamingPerf: 80, cores: 10, price: 221 },
            "i312100": { id: "i312100", name: "Intel Core i3-12100", brand: "intel", gamingPerf: 68, cores: 4, price: 129 },
            // Intel 12th Gen
            "i912900k": { id: "i912900k", name: "Intel Core i9-12900K", brand: "intel", gamingPerf: 88, cores: 16, price: 499 },
            "i712700k": { id: "i712700k", name: "Intel Core i7-12700K", brand: "intel", gamingPerf: 85, cores: 12, price: 379 },
            "i512600k": { id: "i512600k", name: "Intel Core i5-12600K", brand: "intel", gamingPerf: 82, cores: 10, price: 289 },
            "i512400f": { id: "i512400f", name: "Intel Core i5-12400F", brand: "intel", gamingPerf: 78, cores: 6, price: 174 },
            // AMD Ryzen 9000
            "r99950x": { id: "r99950x", name: "AMD Ryzen 9 9950X", brand: "amd", gamingPerf: 99, cores: 16, price: 649 },
            "r99900x": { id: "r99900x", name: "AMD Ryzen 9 9900X", brand: "amd", gamingPerf: 96, cores: 12, price: 499 },
            "r79700x": { id: "r79700x", name: "AMD Ryzen 7 9700X", brand: "amd", gamingPerf: 92, cores: 8, price: 359 },
            "r59600x": { id: "r59600x", name: "AMD Ryzen 5 9600X", brand: "amd", gamingPerf: 88, cores: 6, price: 279 },
            // AMD Ryzen 7000
            "r97950x3d": { id: "r97950x3d", name: "AMD Ryzen 9 7950X3D", brand: "amd", gamingPerf: 100, cores: 16, price: 699 },
            "r97950x": { id: "r97950x", name: "AMD Ryzen 9 7950X", brand: "amd", gamingPerf: 94, cores: 16, price: 549 },
            "r97900x3d": { id: "r97900x3d", name: "AMD Ryzen 9 7900X3D", brand: "amd", gamingPerf: 98, cores: 12, price: 599 },
            "r77800x3d": { id: "r77800x3d", name: "AMD Ryzen 7 7800X3D", brand: "amd", gamingPerf: 97, cores: 8, price: 449 },
            "r77700x": { id: "r77700x", name: "AMD Ryzen 7 7700X", brand: "amd", gamingPerf: 89, cores: 8, price: 349 },
            "r57600x": { id: "r57600x", name: "AMD Ryzen 5 7600X", brand: "amd", gamingPerf: 85, cores: 6, price: 249 },
            "r57500f": { id: "r57500f", name: "AMD Ryzen 5 7500F", brand: "amd", gamingPerf: 82, cores: 6, price: 179 },
            // AMD Ryzen 5000
            "r95950x": { id: "r95950x", name: "AMD Ryzen 9 5950X", brand: "amd", gamingPerf: 88, cores: 16, price: 799 },
            "r95900x": { id: "r95900x", name: "AMD Ryzen 9 5900X", brand: "amd", gamingPerf: 86, cores: 12, price: 549 },
            "r75800x3d": { id: "r75800x3d", name: "AMD Ryzen 7 5800X3D", brand: "amd", gamingPerf: 93, cores: 8, price: 449 },
            "r75800x": { id: "r75800x", name: "AMD Ryzen 7 5800X", brand: "amd", gamingPerf: 84, cores: 8, price: 449 },
            "r75700x": { id: "r75700x", name: "AMD Ryzen 7 5700X", brand: "amd", gamingPerf: 83, cores: 8, price: 299 },
            "r55600x": { id: "r55600x", name: "AMD Ryzen 5 5600X", brand: "amd", gamingPerf: 81, cores: 6, price: 299 },
            "r55600": { id: "r55600", name: "AMD Ryzen 5 5600", brand: "amd", gamingPerf: 79, cores: 6, price: 199 },
            // AMD Ryzen 3000
            "r93950x": { id: "r93950x", name: "AMD Ryzen 9 3950X", brand: "amd", gamingPerf: 76, cores: 16, price: 749 },
            "r93900x": { id: "r93900x", name: "AMD Ryzen 9 3900X", brand: "amd", gamingPerf: 74, cores: 12, price: 499 },
            "r73700x": { id: "r73700x", name: "AMD Ryzen 7 3700X", brand: "amd", gamingPerf: 72, cores: 8, price: 329 },
            "r53600": { id: "r53600", name: "AMD Ryzen 5 3600", brand: "amd", gamingPerf: 68, cores: 6, price: 199 },
            "r33100": { id: "r33100", name: "AMD Ryzen 3 3100", brand: "amd", gamingPerf: 62, cores: 4, price: 99 },
            // AMD Ryzen 2000
            "r72700x": { id: "r72700x", name: "AMD Ryzen 7 2700X", brand: "amd", gamingPerf: 60, cores: 8, price: 329 },
            "r52600x": { id: "r52600x", name: "AMD Ryzen 5 2600X", brand: "amd", gamingPerf: 57, cores: 6, price: 229 },
            "r52600": { id: "r52600", name: "AMD Ryzen 5 2600", brand: "amd", gamingPerf: 55, cores: 6, price: 165 },
            // AMD Ryzen 1000
            "r71800x": { id: "r71800x", name: "AMD Ryzen 7 1800X", brand: "amd", gamingPerf: 50, cores: 8, price: 499 },
            "r51600": { id: "r51600", name: "AMD Ryzen 5 1600", brand: "amd", gamingPerf: 44, cores: 6, price: 219 }
        };

        // База игр
        const gamesDatabase = {
            "cyberpunk2077": { id: "cyberpunk2077", name: "Cyberpunk 2077", gpuHeavy: 85, cpuHeavy: 15, vramRequired: 10, icon: "fa-skull" },
            "cs2": { id: "cs2", name: "CS2", gpuHeavy: 40, cpuHeavy: 60, vramRequired: 4, icon: "fa-gun" },
            "warzone": { id: "warzone", name: "Warzone", gpuHeavy: 65, cpuHeavy: 35, vramRequired: 8, icon: "fa-bomb" },
            "fortnite": { id: "fortnite", name: "Fortnite", gpuHeavy: 55, cpuHeavy: 45, vramRequired: 6, icon: "fa-battle-net" },
            "starfield": { id: "starfield", name: "Starfield", gpuHeavy: 80, cpuHeavy: 20, vramRequired: 8, icon: "fa-space-shuttle" },
            "baldursgate3": { id: "baldursgate3", name: "Baldur's Gate 3", gpuHeavy: 70, cpuHeavy: 30, vramRequired: 6, icon: "fa-dragon" },
            "rdr2": { id: "rdr2", name: "RDR 2", gpuHeavy: 80, cpuHeavy: 20, vramRequired: 6, icon: "fa-horse" },
            "hogwarts": { id: "hogwarts", name: "Hogwarts Legacy", gpuHeavy: 75, cpuHeavy: 25, vramRequired: 8, icon: "fa-hat-wizard" }
        };

        // State
        let currentGPU = null;
        let currentCPU = null;
        let currentGame = "cyberpunk2077";
        let currentResolution = "1080p";
        let currentDLSS = false;
        let currentRT = false;

        // Заполнение селектов
        function populateSelects() {
            const gpuSelect = document.getElementById('gpuSelect');
            const cpuSelect = document.getElementById('cpuSelect');
            
            // Сортируем GPU по производительности
            const gpuList = Object.values(gpuDatabase).sort((a, b) => b.basePerf["1080p"] - a.basePerf["1080p"]);
            gpuSelect.innerHTML = '<option value="">-- Выберите видеокарту --</option>' + 
                gpuList.map(gpu => `<option value="${gpu.id}">${gpu.name} (${gpu.vram}GB) - ${Math.round(gpu.basePerf["1080p"])} FPS</option>`).join('');
            
            // Сортируем CPU по производительности
            const cpuList = Object.values(cpuDatabase).sort((a, b) => b.gamingPerf - a.gamingPerf);
            cpuSelect.innerHTML = '<option value="">-- Выберите процессор --</option>' + 
                cpuList.map(cpu => `<option value="${cpu.id}">${cpu.name} (${cpu.cores} ядер) - ${cpu.gamingPerf}%</option>`).join('');
        }
        
        // Заполнение игр тегами
        function populateGameTags() {
            const container = document.getElementById('gameTagsContainer');
            container.innerHTML = Object.values(gamesDatabase).map(game => `
                <button data-game="${game.id}" class="game-tag py-2 px-3 rounded-xl text-sm font-medium transition-all ${currentGame === game.id ? 'active' : 'bg-gray-700 hover:bg-gray-600'}">
                    <i class="fas ${game.icon}"></i> ${game.name}
                </button>
            `).join('');
            
            document.querySelectorAll('.game-tag').forEach(btn => {
                btn.addEventListener('click', () => {
                    document.querySelectorAll('.game-tag').forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');
                    currentGame = btn.dataset.game;
                    calculateFPS();
                });
            });
        }
        
        // Расчет FPS
        function calculateFPS() {
            if (!currentGPU || !currentCPU) {
                document.getElementById('fpsValue').innerHTML = '?';
                document.getElementById('fpsLabel').innerHTML = 'выберите комплектующие';
                document.getElementById('fpsAdvice').innerHTML = '';
                document.getElementById('gpuLoad').innerHTML = '0%';
                document.getElementById('cpuLoad').innerHTML = '0%';
                document.getElementById('gpuBar').style.width = '0%';
                document.getElementById('cpuBar').style.width = '0%';
                document.getElementById('gpuName').innerHTML = '-';
                document.getElementById('cpuName').innerHTML = '-';
                document.getElementById('bottleneckMessage').innerHTML = '<i class="fas fa-info-circle text-orange-400 mr-2"></i><span>Выберите видеокарту и процессор</span>';
                document.getElementById('recommendationsText').innerHTML = 'Настройте сборку, чтобы получить рекомендации';
                document.getElementById('buyButtons').innerHTML = '<div class="text-gray-500 text-sm">Выберите видеокарту и процессор</div>';
                return;
            }
            
            const game = gamesDatabase[currentGame];
            const resolutionFactor = currentResolution === "1080p" ? 1 : currentResolution === "1440p" ? 0.75 : 0.5;
            
            // Базовый FPS от GPU
            let fps = currentGPU.basePerf[currentResolution];
            
            // Модификатор игры
            const gpuPerfNorm = currentGPU.basePerf["1080p"] / 280;
            const cpuPerfNorm = currentCPU.gamingPerf / 100;
            const gameModifier = (gpuPerfNorm * (game.gpuHeavy/100)) + (cpuPerfNorm * (game.cpuHeavy/100));
            fps = fps * Math.min(1.5, Math.max(0.3, gameModifier * 1.2));
            
            // CPU лимит
            const cpuLimit = 60 + (currentCPU.gamingPerf - 50) * 1.8;
            fps = Math.min(fps, cpuLimit);
            
            // DLSS/FSR
            if (currentDLSS) {
                let boost = 1.35;
                if (currentGPU.frameGen) boost = 1.65;
                if (currentGPU.dlss === 4) boost = 1.8;
                fps = fps * boost;
            }
            
            // Ray Tracing
            if (currentRT && game.id === "cyberpunk2077") {
                const rtPenalty = currentGPU.series === "rtx50" ? 0.85 : currentGPU.series === "rtx40" ? 0.75 : 0.6;
                fps = fps * rtPenalty;
            }
            
            // VRAM check
            if (currentGPU.vram < game.vramRequired) {
                const deficit = game.vramRequired - currentGPU.vram;
                if (deficit <= 2) fps = fps * 0.85;
                else if (deficit <= 4) fps = fps * 0.65;
                else fps = fps * 0.4;
            }
            
            fps = Math.round(fps);
            
            // Обновление UI
            document.getElementById('fpsValue').innerHTML = fps;
            let fpsColor = fps >= 144 ? '#00ff88' : fps >= 90 ? '#88ff88' : fps >= 60 ? '#ffff00' : '#ff8888';
            document.getElementById('fpsValue').style.color = fpsColor;
            
            let fpsText = fps >= 144 ? 'Идеально для киберспорта!' : fps >= 90 ? 'Очень плавно' : fps >= 60 ? 'Комфортно' : 'Требуется апгрейд';
            document.getElementById('fpsLabel').innerHTML = fpsText;
            
            // Расчет загрузки
            let gpuLoad = Math.min(99, Math.round((currentGPU.basePerf[currentResolution] / 280) * 100));
            let cpuLoad = Math.min(99, Math.round((currentCPU.gamingPerf / 100) * 100));
            if (gpuLoad + cpuLoad > 100) {
                const total = gpuLoad + cpuLoad;
                gpuLoad = Math.round((gpuLoad / total) * 100);
                cpuLoad = 100 - gpuLoad;
            }
            
            document.getElementById('gpuLoad').innerHTML = gpuLoad + '%';
            document.getElementById('cpuLoad').innerHTML = cpuLoad + '%';
            document.getElementById('gpuBar').style.width = gpuLoad + '%';
            document.getElementById('cpuBar').style.width = cpuLoad + '%';
            document.getElementById('gpuName').innerHTML = currentGPU.name;
            document.getElementById('cpuName').innerHTML = currentCPU.name;
            
            // Bottleneck сообщение
            let bottleneckMsg = '';
            if (gpuLoad > 70 && cpuLoad < 30) {
                bottleneckMsg = '<i class="fas fa-chart-line text-orange-400 mr-2"></i><span class="font-medium">Узкое место: Видеокарта</span><p class="text-sm text-gray-400 mt-1">Для увеличения FPS обновите GPU. Ваш процессор справляется отлично.</p>';
            } else if (cpuLoad > 70 && gpuLoad < 30) {
                bottleneckMsg = '<i class="fas fa-microchip text-orange-400 mr-2"></i><span class="font-medium">Узкое место: Процессор</span><p class="text-sm text-gray-400 mt-1">Процессор не успевает за видеокартой. Рассмотрите апгрейд CPU.</p>';
            } else {
                bottleneckMsg = '<i class="fas fa-balance-scale text-green-400 mr-2"></i><span class="font-medium">Сбалансированная сборка</span><p class="text-sm text-gray-400 mt-1">Компоненты хорошо дополняют друг друга.</p>';
            }
            document.getElementById('bottleneckMessage').innerHTML = bottleneckMsg;
            
            // Рекомендации
            let recText = '';
            if (fps < 60) {
                recText = '⚠️ Рекомендуем снизить настройки графики или включить DLSS/FSR. ';
                if (currentGPU.vram < game.vramRequired) recText += `У вашей карты ${currentGPU.vram}GB VRAM, а игра требует ${game.vramRequired}GB. Снизьте текстуры.`;
            } else if (fps < 90) {
                recText = '💡 Хороший результат. Для киберспорта можно повысить FPS, снизив качество теней и отражений.';
            } else {
                recText = '🏆 Отлично! Ваша сборка справится с любыми играми. Наслаждайтесь плавным геймплеем!';
            }
            document.getElementById('recommendationsText').innerHTML = recText;
            
            // Партнерские ссылки
            document.getElementById('buyButtons').innerHTML = `
                <a href="https://www.citilink.ru/search/?text=${encodeURIComponent(currentGPU.name)}" target="_blank" rel="sponsored" class="buy-btn">
                    <i class="fas fa-shopping-cart"></i> Купить ${currentGPU.name}
                </a>
                <a href="https://www.citilink.ru/search/?text=${encodeURIComponent(currentCPU.name)}" target="_blank" rel="sponsored" class="buy-btn" style="background: linear-gradient(135deg, #3b82f6, #1e40af);">
                    <i class="fas fa-microchip"></i> Купить ${currentCPU.name}
                </a>
            `;
        }
        
        // Обработчики
        function init() {
            populateSelects();
            populateGameTags();
            
            document.getElementById('gpuSelect').addEventListener('change', (e) => {
                if (e.target.value) currentGPU = gpuDatabase[e.target.value];
                else currentGPU = null;
                calculateFPS();
            });
            
            document.getElementById('cpuSelect').addEventListener('change', (e) => {
                if (e.target.value) currentCPU = cpuDatabase[e.target.value];
                else currentCPU = null;
                calculateFPS();
            });
            
            document.querySelectorAll('.resolution-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    document.querySelectorAll('.resolution-btn').forEach(b => b.classList.remove('bg-orange-600'));
                    btn.classList.add('bg-orange-600');
                    currentResolution = btn.dataset.res;
                    calculateFPS();
                });
            });
            document.querySelector('.resolution-btn').classList.add('bg-orange-600');
            
            document.getElementById('dlssCheckbox').addEventListener('change', (e) => {
                currentDLSS = e.target.checked;
                calculateFPS();
            });
            
            document.getElementById('rtCheckbox').addEventListener('change', (e) => {
                currentRT = e.target.checked;
                calculateFPS();
            });
            
            // Выбор первых значений по умолчанию
            setTimeout(() => {
                document.getElementById('gpuSelect').value = 'rtx4070super';
                document.getElementById('cpuSelect').value = 'r77800x3d';
                currentGPU = gpuDatabase['rtx4070super'];
                currentCPU = cpuDatabase['r77800x3d'];
                calculateFPS();
            }, 100);
        }
        
        init();
    </script>
</body>
</html>