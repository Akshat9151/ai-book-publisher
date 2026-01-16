document.addEventListener("DOMContentLoaded", () => {
    // ✍️ REWRITE FORM
    const rewriteForm = document.getElementById("rewriteForm");
    const rewriteResult = document.getElementById("result");

    rewriteForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const chapterNum = parseInt(document.getElementById("chapter").value);
        if (isNaN(chapterNum)) {
            rewriteResult.innerHTML = "<p style='color:red;'>❌ Please enter a valid chapter number.</p>";
            return;
        }

        rewriteResult.innerHTML = "⏳ Rewriting... Please wait.";

        try {
            const response = await fetch("/rewrite-chapter", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ chapter: chapterNum })
            });

            const data = await response.json();

            if (data.success) {
                const filename = data.saved_path?.split("/")?.pop() || "output.txt";
                rewriteResult.innerHTML = `
                    <p><strong>✅ Rewritten Content (Editable):</strong></p>
                    <textarea id="editedText" rows="20" style="width:100%;">${data.rewritten_content}</textarea>
                    <p>💾 <button id="submitEdit">Submit Human Edit</button></p>
                    <p>🧠 <button id="reviewBtn">Review Chapter</button></p>
                    <p>⬇️ <a href="/download/${filename}" download>Download File</a></p>
                    <div id="editStatus"></div>
                    <div id="reviewOutput" style="margin-top: 20px;"></div>
                `;

                // Submit Human Edit
                document.getElementById("submitEdit").addEventListener("click", async () => {
                    const editedContent = document.getElementById("editedText").value;
                    const submitResponse = await fetch("/submit-human-edit", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ filename: filename, content: editedContent })
                    });

                    const result = await submitResponse.json();
                    document.getElementById("editStatus").innerHTML = result.success
                        ? `<p style="color:green;">✅ ${result.message}</p>`
                        : `<p style="color:red;">❌ ${result.error}</p>`;
                });

                // Review Chapter Button
                document.getElementById("reviewBtn").addEventListener("click", async () => {
                    const response = await fetch("/review-chapter", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ chapter: chapterNum })
                    });

                    const review = await response.json();
                    const output = document.getElementById("reviewOutput");

                    if (review.success) {
                        output.innerHTML = `
                            <p><strong>🔍 Review Score:</strong> ${review.review_score} / 10</p>
                            <p><strong>📝 AI Comments:</strong> ${review.comments}</p>
                        `;
                    } else {
                        output.innerHTML = `<p style="color:red;">❌ ${review.error}</p>`;
                    }
                });

            } else {
                rewriteResult.innerHTML = `<p style="color:red;">❌ ${data.error}</p>`;
            }
        } catch (err) {
            rewriteResult.innerHTML = `<p style="color:red;">❌ Request failed: ${err.message}</p>`;
        }
    });

    // 🔍 SCRAPE FORM
    const scrapeForm = document.getElementById("scrapeForm");
    const scrapeResult = document.getElementById("scrapeResult");

    scrapeForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const url = document.getElementById("url").value.trim();
        const chapter = parseInt(document.getElementById("chapterNumber").value);

        if (!url || isNaN(chapter)) {
            scrapeResult.innerHTML = "<p style='color:red;'>❌ Please enter both a valid URL and chapter number.</p>";
            return;
        }

        scrapeResult.innerHTML = "⏳ Scraping... Please wait.";

        try {
            const response = await fetch("/scrape-chapter", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ url, chapter_number: chapter })
            });

            const data = await response.json();

            if (data.success) {
                scrapeResult.innerHTML = `
                    <p><strong>✅ Chapter scraped and saved!</strong></p>
                    <p><strong>Reward Score:</strong> ${data.reward_score}</p>
                    <p><strong>Word Count:</strong> ${data.words}</p>
                    <img src="/${data.screenshot_path}" alt="Screenshot" width="100%">
                `;
            } else {
                scrapeResult.innerHTML = `<p style="color:red;">❌ ${data.error || "Failed to scrape."}</p>`;
            }
        } catch (err) {
            scrapeResult.innerHTML = `<p style="color:red;">❌ Request failed: ${err.message}</p>`;
        }
    });
});
