# Aura — Multi-Agent RAG İşe Alım Asistanı

Aura, aday CV'lerini iş ilanlarıyla karşılaştırarak yapılandırılmış uyumluluk değerlendirmeleri üreten uçtan uca bir **Multi-Agent Retrieval-Augmented Generation (RAG)** sistemidir.

**Python, FastAPI, LangChain, LangGraph ve ChromaDB** kullanılarak geliştirilen Aura; gereksinimleri analiz etmek, semantik arama ile ilgili bağlamı çekmek ve modüler bir REST API üzerinden açıklanabilir aday raporları sunmak için uzmanlaşmış agent'ları orkestre eder.

---

## Mimari Genel Bakış

Aura, işe alım değerlendirme sürecini **LangGraph** iş akışı üzerinden koordine edilen uzmanlaşmış agent'lara böler:

```mermaid
flowchart TD
    Client["İstemci / FastAPI REST API"] --> Workflow["LangGraph Orkestrasyonu"]
    Workflow --> CVAgent["CV Analiz Agent'ı"]
    Workflow --> JDAgent["İş İlanı Analiz Agent'ı"]
    CVAgent --> Chroma[("ChromaDB Vektör Veritabanı")]
    JDAgent --> Chroma
    Chroma --> MatchAgent["Eşleştirme Agent'ı"]
    MatchAgent --> Report["Yapılandırılmış Değerlendirme Raporu"]
```

### Uzmanlaşmış Agent'lar
- **CV Agent:** Aday profillerini, teknik yetkinlikleri ve iş deneyimlerini CV metinlerinden ayrıştırıp yapılandırır.
- **Job Description (İş İlanı) Agent:** İş ilanlarındaki temel gereksinimleri, sorumlulukları ve aranan nitelikleri çıkarır.
- **Matching Agent:** **ChromaDB** üzerinden semantik arama ile elde edilen bağlamı LLM tabanlı muhakeme ile birleştirerek adayı ilanla karşılaştırır ve yapılandırılmış değerlendirme raporu üretir.

---

## Temel Özellikler

- **Multi-Agent Orkestrasyonu:** LangGraph ve LangChain ile tasarlanmış modüler agent akışı.
- **Semantik Arama ve RAG:** ChromaDB tabanlı doküman indeksleme ve bağlam getirme (retrieval).
- **Yapılandırılmış Aday Raporları:** Uyumluluk skoru, güçlü yönler ve eksik yetkinlik (skill gap) analizleri üretir.
- **Modüler REST API:** Doküman işleme ve yapay zekâ destekli değerlendirme akışları için FastAPI endpoint'leri sunar.

---

## Kullanılan Teknolojiler

- **Programlama Dili:** Python
- **API & Backend:** FastAPI, REST APIs
- **LLM & Agent Framework'leri:** LangChain, LangGraph
- **Vektör Veritabanı:** ChromaDB
- **Yöntemler:** Retrieval-Augmented Generation (RAG), Prompt Engineering, Multi-Agent Systems


---

```

---

## Geliştirme Planı (Roadmap)

- Prompt ve eşleştirme tutarlılığını ölçen otomatik değerlendirme (eval) testlerinin eklenmesi
- Token kullanımı, gecikme süresi ve çalıştırma başına maliyet metriklerinin takip edilmesi
- Doküman ayrıştırma desteğinin ve harici tool/MCP entegrasyonlarının genişletilmesi

---

## Geliştirici

**Pelin Su Sabancı**  
- GitHub: [github.com/pelinssbnc](https://github.com/pelinssbnc)  
- LinkedIn: [linkedin.com/in/pelinssabanci](https://linkedin.com/in/pelinssabanci)
