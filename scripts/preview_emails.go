// Renders each email in emails/ with its sample data, the same way the backend does,
// and writes the results to emails/preview/ to open in a browser.
//
//	go run scripts/preview_emails.go
//
// Pass the backend's pkg/templates folder to render its current emails with the same
// samples into emails/preview/before/, to compare the old look with the new.
//
//	go run scripts/preview_emails.go ../rumpty-backend/pkg/templates
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"html/template"
	"os"
	"path/filepath"
	"strings"
)

func main() {
	src, out := "emails", "emails/preview"
	if len(os.Args) > 1 {
		src, out = os.Args[1], "emails/preview/before"
	}
	tmpl := template.Must(template.ParseGlob(filepath.Join(src, "*.html")))
	samples, err := filepath.Glob("emails/samples/*.json")
	if err != nil {
		panic(err)
	}
	if err := os.MkdirAll(out, 0o755); err != nil {
		panic(err)
	}
	for _, sample := range samples {
		name := strings.TrimSuffix(filepath.Base(sample), ".json")
		raw, err := os.ReadFile(sample)
		if err != nil {
			panic(err)
		}
		var data map[string]any
		if err := json.Unmarshal(raw, &data); err != nil {
			panic(fmt.Errorf("%s: %w", sample, err))
		}
		var html bytes.Buffer
		if err := tmpl.ExecuteTemplate(&html, name+".html", data); err != nil {
			panic(err)
		}
		path := filepath.Join(out, name+".html")
		if err := os.WriteFile(path, html.Bytes(), 0o644); err != nil {
			panic(err)
		}
		fmt.Println(path)
	}
}
