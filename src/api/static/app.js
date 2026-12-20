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

  const DISH_DISPLAY_NAMES = {
    avokado_tost: "Avokado Tost",
    baklava: "Baklava",
    borek: "Börek",
    bulgur_pilavi: "Bulgur Pilavı",
    domates_corbasi: "Domates Çorbası",
    etli_nohut: "Etli Nohut",
    firin_sebze: "Fırın Sebze",
    gozleme: "Gözleme",
    hamsi_tava: "Hamsi Tava",
    izgara_tavuk: "Izgara Tavuk",
    karniyarik: "Karnıyarık",
    kek: "Kek",
    kisir: "Kısır",
    kofte: "Köfte",
    kurabiye: "Kurabiye",
    kuru_fasulye: "Kuru Fasulye",
    lahmacun: "Lahmacun",
    manti: "Mantı",
    mercimek_corbasi: "Mercimek Çorbası",
    midye: "Midye",
    omlet: "Omlet",
    pankek: "Pankek",
    patates_kizartmasi: "Patates Kızartması",
    pirinc_pilavi: "Pirinç Pilavı",
    pizza: "Pizza",
    simit: "Simit",
    sutlac: "Sütlaç",
    tavuk_suyu_corba: "Tavuk Suyu Çorba",
    yaprak_sarma: "Yaprak Sarma",
    zeytinyagli_fasulye: "Zeytinyağlı Fasulye",
  };

  function formatDishName(raw) {
    if (DISH_DISPLAY_NAMES[raw]) {
      return DISH_DISPLAY_NAMES[raw];
    }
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

  function renderSupportedDishes() {
    dishesGrid.innerHTML = "";
    const names = Object.values(DISH_DISPLAY_NAMES).sort((a, b) => a.localeCompare(b, "tr"));
    for (const name of names) {
      const tag = document.createElement("span");
      tag.className = "dish-tag";
      tag.textContent = name;
      dishesGrid.appendChild(tag);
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

  function renderVerdict(allergyData, chosenKeys) {
    verdictList.innerHTML = "";
    verdictList.classList.add("hidden");
    verdictDisclaimer.classList.add("hidden");

    if (!chosenKeys.length || !allergyData) {
      verdictBanner.className = "alert-banner alert-info";
      verdictIcon.textContent = "i";
      verdictTitle.textContent = "Alerjen Seçimi Yapılmadı";
      verdictBody.textContent =
        "Kişisel alerjen riskinizi kontrol etmek için sol panelden alerjenlerinizi seçip tekrar analiz edebilirsiniz.";
      return;
    }

    if (allergyData.safe === false) {
      verdictBanner.className = "alert-banner alert-danger";
      verdictIcon.textContent = "!";
      verdictTitle.textContent = "Dikkat: Alerjen Riski Tespit Edildi!";
      const dishTr = formatDishName(allergyData.class_name);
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

  function renderPrediction(predData, elapsedMs) {
    const pct = (predData.confidence * 100).toFixed(1);
    top1Name.textContent = formatDishName(predData.class_name);
    top1Confidence.textContent = `%${pct}`;
    top1Bar.style.width = `${Math.min(100, Math.max(2, predData.confidence * 100))}%`;
    latencyBadge.textContent = `Süre: ${Math.round(elapsedMs)} ms`;
    rawClassBadge.textContent = predData.class_name;

    top5List.innerHTML = "";
    for (const entry of predData.top5 || []) {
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
      top5List.appendChild(row);
    }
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
      renderVerdict(allergyData, chosenKeys);
      renderPrediction(predData, elapsedMs);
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

  analyzeBtn.addEventListener("click", runAnalysis);

  // Initialize
  renderAllergenChips();
  renderSupportedDishes();
  updateAnalyzeButton();
  checkHealth();
})();
