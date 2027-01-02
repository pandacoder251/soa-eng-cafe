import { useEffect, useRef, useState } from "react";
import { getDocument, GlobalWorkerOptions } from "pdfjs-dist";
import pdfWorkerUrl from "pdfjs-dist/build/pdf.worker.min.mjs?url";

GlobalWorkerOptions.workerSrc = pdfWorkerUrl;

function PdfPage({ pdfDocument, pageNumber, scrollRootRef }) {
  const containerRef = useRef(null);
  const canvasRef = useRef(null);
  const [containerWidth, setContainerWidth] = useState(0);
  const [pageAspectRatio, setPageAspectRatio] = useState(0.707);
  const [isNearViewport, setIsNearViewport] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const container = containerRef.current;
    const scrollRoot = scrollRootRef.current;
    if (!container || !scrollRoot) {
      return undefined;
    }

    const intersectionObserver = new IntersectionObserver(
      ([entry]) => setIsNearViewport(entry.isIntersecting),
      { root: scrollRoot, rootMargin: "600px 0px" },
    );
    intersectionObserver.observe(container);

    const observer = new ResizeObserver(([entry]) => {
      setContainerWidth(Math.floor(entry.contentRect.width));
    });
    observer.observe(container);

    return () => {
      intersectionObserver.disconnect();
      observer.disconnect();
    };
  }, [scrollRootRef]);

  useEffect(() => {
    if (!containerWidth || !isNearViewport) {
      const canvas = canvasRef.current;
      if (canvas) {
        canvas.width = 0;
        canvas.height = 0;
        canvas.style.width = "0px";
        canvas.style.height = "0px";
      }
      return undefined;
    }

    let cancelled = false;
    let renderTask;

    pdfDocument
      .getPage(pageNumber)
      .then((page) => {
        if (cancelled) {
          return;
        }

        const baseViewport = page.getViewport({ scale: 1 });
        const scale = Math.min(containerWidth / baseViewport.width, 1.5);
        const viewport = page.getViewport({ scale });
        setPageAspectRatio(viewport.width / viewport.height);
        const outputScale = Math.min(window.devicePixelRatio || 1, 2);
        const canvas = canvasRef.current;
        const context = canvas?.getContext("2d", { alpha: false });

        if (!canvas || !context) {
          throw new Error("The browser could not create a PDF page canvas.");
        }

        canvas.width = Math.ceil(viewport.width * outputScale);
        canvas.height = Math.ceil(viewport.height * outputScale);
        canvas.style.width = `${viewport.width}px`;
        canvas.style.height = `${viewport.height}px`;

        renderTask = page.render({
          canvasContext: context,
          viewport: page.getViewport({ scale: scale * outputScale }),
        });
        return renderTask.promise;
      })
      .catch((renderError) => {
        if (!cancelled && renderError.name !== "RenderingCancelledException") {
          setError(`Could not render PDF page ${pageNumber}: ${renderError.message}`);
        }
      });

    return () => {
      cancelled = true;
      renderTask?.cancel();
    };
  }, [containerWidth, isNearViewport, pageNumber, pdfDocument]);

  return (
    <div
      ref={containerRef}
      className="protected-pdf-page"
      aria-label={`PDF page ${pageNumber}`}
      style={{ aspectRatio: pageAspectRatio }}
    >
      <canvas ref={canvasRef} aria-hidden="true" />
      {error && <p className="protected-pdf-error" role="alert">{error}</p>}
    </div>
  );
}

export default function ProtectedPdfViewer({ src, title }) {
  const scrollRootRef = useRef(null);
  const [pdfDocument, setPdfDocument] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;
    const loadingTask = getDocument({ url: src });

    loadingTask.promise
      .then((document) => {
        if (cancelled) {
          void document.destroy();
          return;
        }
        setPdfDocument(document);
        setError("");
      })
      .catch((loadError) => {
        if (!cancelled) {
          setError(`Could not load this PDF: ${loadError.message}`);
        }
      });

    return () => {
      cancelled = true;
      void loadingTask.destroy();
      setPdfDocument(null);
    };
  }, [src]);

  useEffect(() => {
    const preventPrintShortcut = (event) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "p") {
        event.preventDefault();
        event.stopPropagation();
      }
    };

    window.addEventListener("keydown", preventPrintShortcut, true);
    return () => {
      window.removeEventListener("keydown", preventPrintShortcut, true);
    };
  }, []);

  return (
    <>
      <div
        ref={scrollRootRef}
        className="protected-pdf-viewer"
        role="region"
        aria-label={`${title} pages`}
        onContextMenu={(event) => event.preventDefault()}
        onDragStart={(event) => event.preventDefault()}
      >
        {error && <p className="protected-pdf-error" role="alert">{error}</p>}
        {!error && !pdfDocument && <p className="protected-pdf-status">Loading PDF…</p>}
        {pdfDocument &&
          Array.from({ length: pdfDocument.numPages }, (_, index) => (
            <PdfPage
              key={index + 1}
              pdfDocument={pdfDocument}
              pageNumber={index + 1}
              scrollRootRef={scrollRootRef}
            />
          ))}
      </div>
      <p className="newsletter-print-warning">
        Printing is disabled for this publication.
      </p>
    </>
  );
}
