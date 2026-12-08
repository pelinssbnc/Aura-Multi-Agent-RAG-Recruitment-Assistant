const MAX_BYTES = 10 * 1024 * 1024;

export function validatePdfFile(file: File): string {
  const notPdf =
    !/\.pdf$/i.test(file.name) ||
    (file.type && file.type !== "application/pdf");
  if (notPdf) {
    return "Lütfen PDF biçiminde bir dosya seçin.";
  }
  if (file.size === 0) {
    return "Bu dosya boş. Başka bir PDF seçin.";
  }
  if (file.size > MAX_BYTES) {
    return "Dosya 10 MB sınırını aşıyor.";
  }
  return "";
}

export const PDF_MAX_LABEL = "Yalnızca PDF · Belge başına en fazla 10 MB";