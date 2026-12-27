// Package invoices serves customer invoices.
package invoices

import (
	"encoding/json"
	"net/http"
)

// Invoice is a bill sent to one customer.
type Invoice struct {
	ID         string `json:"id"`
	CustomerID string `json:"customer_id"`
	Address    string `json:"address"`
	TotalCents int    `json:"total_cents"`
}

// Store finds invoices of all customers by ID.
type Store interface {
	Find(id string) (Invoice, bool)
}

// Authenticator returns the ID of the signed-in customer.
type Authenticator func(*http.Request) (customerID string, ok bool)

// Show returns the invoice named by the id query parameter.
func Show(store Store, authenticate Authenticator) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		if _, ok := authenticate(r); !ok {
			http.Error(w, "Sign in first", http.StatusUnauthorized)
			return
		}
		invoice, ok := store.Find(r.URL.Query().Get("id"))
		if !ok {
			http.NotFound(w, r)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(invoice)
	}
}
