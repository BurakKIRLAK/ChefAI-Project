(() => {
  "use strict";

  const STORAGE_KEY = "chefai_selected_allergens";
  const MAX_FILE_BYTES = 10 * 1024 * 1024;
  const ALLOWED_TYPES = new Set(["image/jpeg", "image/png", "image/webp"]);

  const ALLERGEN_OPTIONS = [
    { key: "gluten", label: "Gluten", icon: "🌾" },
    { key: "sut", label: "Süt", icon: "🥛" },
    { key: "yumurta", label: "Yumurta", icon: "🥚" },
    { key: "et", label: "Et", icon: "🥩" },
    { key: "tavuk", label: "Tavuk", icon: "🍗" },
    { key: "avokado", label: "Avokado", icon: "🥑" },
    { key: "nohut", label: "Nohut", icon: "🫘" },
    { key: "balik", label: "Balık / Deniz Ürünü", icon: "🐟" },
    { key: "findik", label: "Fındık / Kuruyemiş", icon: "🌰" },
  ];

  const ALLERGEN_LABEL_MAP = Object.fromEntries(
    ALLERGEN_OPTIONS.map((item) => [item.key, item.label])
  );

  // Populated dynamically from GET /dishes; keeps a clean fallback formatter
  const dishDisplayMap = {};

  function formatDishName(raw, explicitDisplayName) {
    if (explicitDisplayName) return explicitDisplayName;
    if (dishDisplayMap[raw]) return dishDisplayMap[raw];
    return String(raw || "")
      .split("_")
      .filter(Boolean)
      .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
      .join(" ");
  }

  function formatModelShortName(modelName) {
    if (!modelName) return "Model";
    if (modelName.includes("efficientnetv2_b0")) return "EfficientNetV2-B0";
    if (modelName.includes("resnet50")) return "ResNet-50";
    return modelName;
  }

  function formatBytes(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  }

  // DOM Elements
  const statusPill = document.getElementById("status-pill");
  const statusText = document.getElementById("status-text");
  const dropZone = document.getElementById("drop-zone");
  const fileInput = document.getElementById("file-input");
  const dropPlaceholder = document.getElementById("drop-placeholder");
  const previewContainer = document.getElementById("preview-container");
  const previewImage = document.getElementById("preview-image");
  const fileNameEl = document.getElementById("file-name");
  const fileSizeEl = document.getElementById("file-size");
  const changeFileBtn = document.getElementById("change-file-btn");
  const clearFileBtn = document.getElementById("clear-file-btn");
  const uploadErrorEl = document.getElementById("upload-error");

  const allergenChipsEl = document.getElementById("allergen-chips");
  const clearAllergensBtn = document.getElementById("clear-allergens-btn");

  const analyzeBtn = document.getElementById("analyze-btn");
  const analyzeSpinner = document.getElementById("analyze-spinner");
  const analyzeLabel = document.getElementById("analyze-label");

  const resultEmpty = document.getElementById("result-empty");
  const apiError = document.getElementById("api-error");
  const apiErrorMsg = document.getElementById("api-error-msg");
  const resultContent = document.getElementById("result-content");

  // Unknown state elements
  const unknownCard = document.getElementById("unknown-card");
  const unknownMessage = document.getElementById("unknown-message");
  const unknownConfBadge = document.getElementById("unknown-conf-badge");
  const unknownThreshBadge = document.getElementById("unknown-thresh-badge");
  const unknownLatencyBadge = document.getElementById("unknown-latency-badge");
  const unknownTop5List = document.getElementById("unknown-top5-list");
  const openDishesBtn = document.getElementById("open-dishes-btn");

  // Recognized state elements
  const recognizedView = document.getElementById("recognized-view");
  const verdictBanner = document.getElementById("verdict-banner");
  const verdictIcon = document.getElementById("verdict-icon");
  const verdictTitle = document.getElementById("verdict-title");
  const verdictBody = document.getElementById("verdict-body");
  const verdictList = document.getElementById("verdict-list");
  const verdictDisclaimer = document.getElementById("verdict-disclaimer");

  const top1Name = document.getElementById("top1-name");
  const top1Confidence = document.getElementById("top1-confidence");
  const top1Bar = document.getElementById("top1-bar");
  const latencyBadge = document.getElementById("latency-badge");
  const rawClassBadge = document.getElementById("raw-class-badge");
  const top5List = document.getElementById("top5-list");

  // Recipe card elements
  const recipeCard = document.getElementById("recipe-card");
  const recipeTitle = document.getElementById("recipe-title");
  const recipeDesc = document.getElementById("recipe-desc");
  const recipePrep = document.getElementById("recipe-prep");
  const recipeCook = document.getElementById("recipe-cook");
  const recipeServings = document.getElementById("recipe-servings");
  const recipeIngredients = document.getElementById("recipe-ingredients");
  const recipeSteps = document.getElementById("recipe-steps");

  const dishesDrawer = document.getElementById("dishes-drawer");
  const dishesGrid = document.getElementById("dishes-grid");

  let selectedFile = null;
  let previewObjectUrl = null;
  let isAnalyzing = false;
  let selectedAllergens = loadSavedAllergens();

  function loadSavedAllergens() {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return new Set();
      const parsed = JSON.parse(raw);
      if (!Array.isArray(parsed)) return new Set();
      return new Set(parsed.filter((k) => Object.hasOwn(ALLERGEN_LABEL_MAP, k)));
    } catch {
      return new Set();
    }
  }

  function saveAllergens() {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify([...selectedAllergens]));
    } catch {
      // Ignore storage quota / private mode restrictions
    }
  }

  function renderAllergenChips() {
    allergenChipsEl.innerHTML = "";
    for (const item of ALLERGEN_OPTIONS) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip" + (selectedAllergens.has(item.key) ? " selected" : "");
      btn.setAttribute("aria-pressed", String(selectedAllergens.has(item.key)));
      btn.dataset.key = item.key;
      btn.textContent = `${item.icon} ${item.label}`;
      btn.addEventListener("click", () => {
        if (selectedAllergens.has(item.key)) {
          selectedAllergens.delete(item.key);
        } else {
          selectedAllergens.add(item.key);
        }
        saveAllergens();
        renderAllergenChips();
      });
      allergenChipsEl.appendChild(btn);
    }
  }

  async function loadSupportedDishes() {
    try {
      const res = await fetch("/dishes");
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const dishes = await res.json();
      dishesGrid.innerHTML = "";
      dishes.sort((a, b) => a.display_name.localeCompare(b.display_name, "tr"));
      for (const dish of dishes) {
        dishDisplayMap[dish.class_name] = dish.display_name;
        const tag = document.createElement("span");
        tag.className = "dish-tag";
        tag.textContent = dish.display_name;
        if (dish.allergens && dish.allergens.length) {
          const labels = dish.allergens.map((k) => ALLERGEN_LABEL_MAP[k] || k).join(", ");
          tag.title = `Alerjenler: ${labels}`;
        } else {
          tag.title = "Takip edilen 9 alerjeni içermez";
        }
        dishesGrid.appendChild(tag);
      }
    } catch {
      dishesGrid.textContent = "Desteklenen yemek listesi yüklenemedi.";
    }
  }

  function showUploadError(msg) {
    uploadErrorEl.textContent = msg;
    uploadErrorEl.classList.remove("hidden");
  }

  function clearUploadError() {
    uploadErrorEl.textContent = "";
    uploadErrorEl.classList.add("hidden");
  }

  function updateAnalyzeButton() {
    analyzeBtn.disabled = !selectedFile || isAnalyzing;
    analyzeSpinner.classList.toggle("hidden", !isAnalyzing);
    analyzeLabel.textContent = isAnalyzing ? "Analiz ediliyor..." : "Yemeği Analiz Et";
  }

  function setSelectedFile(file) {
    clearUploadError();
    if (!file) return;

    if (!ALLOWED_TYPES.has(file.type)) {
      showUploadError("Desteklenmeyen dosya türü. Lütfen JPEG, PNG veya WebP formatında bir fotoğraf seçin.");
      return;
    }
    if (file.size > MAX_FILE_BYTES) {
      showUploadError("Dosya boyutu çok büyük (maksimum 10 MB). Lütfen daha küçük bir fotoğraf yükleyin.");
      return;
    }

    if (previewObjectUrl) {
      URL.revokeObjectURL(previewObjectUrl);
    }
    selectedFile = file;
    previewObjectUrl = URL.createObjectURL(file);

    previewImage.src = previewObjectUrl;
    fileNameEl.textContent = file.name;
    fileSizeEl.textContent = formatBytes(file.size);

    dropPlaceholder.classList.add("hidden");
    previewContainer.classList.remove("hidden");
    dropZone.classList.add("has-file");
    updateAnalyzeButton();
  }

  function clearSelectedFile() {
    if (previewObjectUrl) {
      URL.revokeObjectURL(previewObjectUrl);
      previewObjectUrl = null;
    }
    selectedFile = null;
    fileInput.value = "";
    previewImage.removeAttribute("src");
    dropPlaceholder.classList.remove("hidden");
    previewContainer.classList.add("hidden");
    dropZone.classList.remove("has-file");
    clearUploadError();
    updateAnalyzeButton();
  }

  async function checkHealth() {
    try {
      const res = await fetch("/health");
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      const modelLabel = formatModelShortName(data.model_name);
      const numClasses = data.num_classes || 30;
      statusPill.className = "status-pill status-ok";
      statusText.textContent = `Çevrimiçi · ${modelLabel} · ${numClasses} Yemek Sınıfı`;
    } catch {
      statusPill.className = "status-pill status-error";
      statusText.textContent = "Servis erişilemiyor";
    }
  }

  function renderTop5Bars(container, top5) {
    container.innerHTML = "";
    for (const entry of top5 || []) {
      const row = document.createElement("div");
      row.className = "top5-row";

      const head = document.createElement("div");
      head.className = "top5-row-head";
      const nameSpan = document.createElement("span");
      nameSpan.textContent = formatDishName(entry.class_name);
      const pctSpan = document.createElement("span");
      pctSpan.className = "top5-row-pct";
      pctSpan.textContent = `%${(entry.confidence * 100).toFixed(1)}`;
      head.append(nameSpan, pctSpan);

      const track = document.createElement("div");
      track.className = "top5-bar-track";
      const fill = document.createElement("div");
      fill.className = "top5-bar-fill";
      fill.style.width = `${Math.min(100, Math.max(1, entry.confidence * 100))}%`;
      track.appendChild(fill);

      row.append(head, track);
      container.appendChild(row);
    }
  }

  function renderVerdict(predData, allergyData, chosenKeys) {
    verdictList.innerHTML = "";
    verdictList.classList.add("hidden");
    verdictDisclaimer.classList.add("hidden");

    const dishTr = formatDishName(predData.class_name, predData.display_name);

    if (!chosenKeys.length || !allergyData) {
      verdictBanner.className = "alert-banner alert-info";
      verdictIcon.textContent = "i";
      verdictTitle.textContent = "Alerjen Seçimi Yapılmadı";
      const dishAllergens = predData.dish_allergens || [];
      if (dishAllergens.length) {
        const labels = dishAllergens.map((k) => ALLERGEN_LABEL_MAP[k] || k).join(", ");
        verdictBody.textContent = `${dishTr} şu olası alerjenleri içerebilir: ${labels}. Kişisel kontrol için soldan alerjenlerinizi seçebilirsiniz.`;
      } else {
        verdictBody.textContent = `${dishTr} takip edilen 9 temel alerjeni içermiyor görünüyor. Kişisel kontrol için soldan alerjenlerinizi seçebilirsiniz.`;
      }
      return;
    }

    if (allergyData.safe === false) {
      verdictBanner.className = "alert-banner alert-danger";
      verdictIcon.textContent = "!";
      verdictTitle.textContent = "Dikkat: Alerjen Riski Tespit Edildi!";
      verdictBody.textContent = `${dishTr} seçtiğiniz şu alerjenleri içerebilir:`;

      const matched = chosenKeys.filter((k) =>
        (allergyData.warnings || []).some((w) => w.toLowerCase().includes(k))
      );
      const displayMatches = matched.length ? matched : allergyData.warnings || [];
      for (const item of displayMatches) {
        const li = document.createElement("li");
        li.textContent = ALLERGEN_LABEL_MAP[item] || item;
        verdictList.appendChild(li);
      }
      verdictList.classList.remove("hidden");
      verdictDisclaimer.classList.remove("hidden");
      return;
    }

    verdictBanner.className = "alert-banner alert-safe";
    verdictIcon.textContent = "✓";
    verdictTitle.textContent = "Seçtiğiniz Alerjenler Açısından Güvenli Görünüyor";
    const labels = chosenKeys.map((k) => ALLERGEN_LABEL_MAP[k] || k).join(", ");
    verdictBody.textContent = `Kontrol edilen alerjenler: ${labels}.`;
    verdictDisclaimer.classList.remove("hidden");
  }

  function renderRecipe(recipe) {
    if (!recipe) {
      recipeCard.classList.add("hidden");
      return;
    }

    recipeTitle.textContent = `${recipe.display_name} Tarifi`;
    recipeDesc.textContent = recipe.description || "";
    recipePrep.textContent = `Hazırlık: ${recipe.prep_time_min} dk`;
    recipeCook.textContent = `Pişirme: ${recipe.cook_time_min} dk`;
    recipeServings.textContent = `Porsiyon: ${recipe.servings}`;

    recipeIngredients.innerHTML = "";
    for (const ing of recipe.ingredients || []) {
      const li = document.createElement("li");
      li.className = "ingredient-item";
      const cb = document.createElement("input");
      cb.type = "checkbox";
      cb.addEventListener("change", () => li.classList.toggle("checked", cb.checked));
      const span = document.createElement("span");
      span.textContent = ing;
      li.append(cb, span);
      recipeIngredients.appendChild(li);
    }

    recipeSteps.innerHTML = "";
    for (const step of recipe.steps || []) {
      const li = document.createElement("li");
      li.textContent = step;
      recipeSteps.appendChild(li);
    }

    recipeCard.classList.remove("hidden");
  }

  function renderUnknownState(predData, elapsedMs) {
    recognizedView.classList.add("hidden");
    recipeCard.classList.add("hidden");
    unknownCard.classList.remove("hidden");

    unknownMessage.textContent =
      predData.message ||
      "Yemek kütüphanemizde bulunamadı. Lütfen desteklenen 30 yemekten birinin net bir fotoğrafını yükleyin.";
    unknownConfBadge.textContent = `En yüksek güven: %${(predData.confidence * 100).toFixed(1)}`;
    const thresh = predData.confidence_threshold != null ? predData.confidence_threshold : 0.5;
    unknownThreshBadge.textContent = `Eşik: %${(thresh * 100).toFixed(0)}`;
    unknownLatencyBadge.textContent = `Süre: ${Math.round(elapsedMs)} ms`;
    renderTop5Bars(unknownTop5List, predData.top5);
  }

  function renderRecognizedState(predData, allergyData, chosenKeys, elapsedMs) {
    unknownCard.classList.add("hidden");
    recognizedView.classList.remove("hidden");

    renderVerdict(predData, allergyData, chosenKeys);

    const pct = (predData.confidence * 100).toFixed(1);
    top1Name.textContent = formatDishName(predData.class_name, predData.display_name);
    top1Confidence.textContent = `%${pct}`;
    top1Bar.style.width = `${Math.min(100, Math.max(2, predData.confidence * 100))}%`;
    latencyBadge.textContent = `Süre: ${Math.round(elapsedMs)} ms`;
    rawClassBadge.textContent = predData.class_name;

    renderTop5Bars(top5List, predData.top5);
    renderRecipe(predData.recipe || (allergyData && allergyData.recipe) || null);
  }

  async function runAnalysis() {
    if (!selectedFile || isAnalyzing) return;
    isAnalyzing = true;
    updateAnalyzeButton();
    apiError.classList.add("hidden");

    const chosenKeys = [...selectedAllergens];
    const start = performance.now();

    try {
      const makeForm = () => {
        const fd = new FormData();
        fd.append("file", selectedFile);
        return fd;
      };

      const predictPromise = fetch("/predict", { method: "POST", body: makeForm() });
      const allergyPromise = chosenKeys.length
        ? fetch(`/check-allergy?allergens=${encodeURIComponent(chosenKeys.join(","))}`, {
            method: "POST",
            body: makeForm(),
          })
        : Promise.resolve(null);

      const [predRes, allergyRes] = await Promise.all([predictPromise, allergyPromise]);
      const elapsedMs = performance.now() - start;

      if (!predRes.ok) {
        const detail = await predRes.json().catch(() => ({}));
        throw new Error(detail.detail || `Tahmin servisi hata döndürdü (HTTP ${predRes.status}).`);
      }
      const predData = await predRes.json();

      let allergyData = null;
      if (allergyRes) {
        if (!allergyRes.ok) {
          const detail = await allergyRes.json().catch(() => ({}));
          throw new Error(detail.detail || `Alerjen kontrolü başarısız oldu (HTTP ${allergyRes.status}).`);
        }
        allergyData = await allergyRes.json();
      }

      resultEmpty.classList.add("hidden");
      resultContent.classList.remove("hidden");

      if (predData.recognized === false) {
        renderUnknownState(predData, elapsedMs);
      } else {
        renderRecognizedState(predData, allergyData, chosenKeys, elapsedMs);
      }
    } catch (err) {
      resultEmpty.classList.add("hidden");
      resultContent.classList.add("hidden");
      apiErrorMsg.textContent = err instanceof Error ? err.message : "Bilinmeyen bir hata oluştu.";
      apiError.classList.remove("hidden");
    } finally {
      isAnalyzing = false;
      updateAnalyzeButton();
    }
  }

  // Event Listeners
  dropZone.addEventListener("click", (e) => {
    if (e.target.closest("button")) return;
    if (!selectedFile) fileInput.click();
  });

  dropZone.addEventListener("keydown", (e) => {
    if ((e.key === "Enter" || e.key === " ") && !selectedFile) {
      e.preventDefault();
      fileInput.click();
    }
  });

  ["dragenter", "dragover"].forEach((evt) => {
    dropZone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropZone.classList.add("drag-active");
    });
  });

  ["dragleave", "drop"].forEach((evt) => {
    dropZone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropZone.classList.remove("drag-active");
    });
  });

  dropZone.addEventListener("drop", (e) => {
    const file = e.dataTransfer && e.dataTransfer.files ? e.dataTransfer.files[0] : null;
    if (file) setSelectedFile(file);
  });

  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) {
      setSelectedFile(fileInput.files[0]);
    }
  });

  changeFileBtn.addEventListener("click", () => fileInput.click());
  clearFileBtn.addEventListener("click", clearSelectedFile);

  clearAllergensBtn.addEventListener("click", () => {
    selectedAllergens.clear();
    saveAllergens();
    renderAllergenChips();
  });

  openDishesBtn.addEventListener("click", () => {
    dishesDrawer.open = true;
    dishesDrawer.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });

  analyzeBtn.addEventListener("click", runAnalysis);

  // Initialize
  renderAllergenChips();
  updateAnalyzeButton();
  checkHealth();
  loadSupportedDishes();
})();
