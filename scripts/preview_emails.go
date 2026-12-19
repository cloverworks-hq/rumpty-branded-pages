// Renders each email in emails/ with its sample data, the same way the backend does,
// and writes the results to emails/preview/ to open in a browser.
//
//	go run scripts/preview_emails.go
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
	tmpl := template.Must(template.ParseGlob("emails/*.html"))
	samples, err := filepath.Glob("emails/samples/*.json")
	if err != nil {
		panic(err)
	}
	if err := os.MkdirAll("emails/preview", 0o755); err != nil {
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
		var out bytes.Buffer
		if err := tmpl.ExecuteTemplate(&out, name+".html", data); err != nil {
			panic(err)
		}
		path := filepath.Join("emails/preview", name+".html")
		if err := os.WriteFile(path, out.Bytes(), 0o644); err != nil {
			panic(err)
		}
		fmt.Println(path)
	}
}
