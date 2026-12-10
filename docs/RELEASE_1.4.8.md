# Yuvomi MCP 1.4.8

Die Menüplanung kann Aufwärmportionen für bis zu zwei Tage nach dem Ende einer Planungsperiode vorausschauend zuordnen. Der Kontext empfiehlt dies, falls Bedarf besteht, standardmässig in jeder zweiten Periode. Der Rhythmus lässt sich in den Integrationsoptionen ändern oder deaktivieren; die Empfehlung basiert auf dem bestehenden Periodenanker.

Das Modell aktiviert die Prüfung mit `prepare_future=true` und verwendet denselben Parameter beim Speichern. Ohne Parameter bleibt das bisherige Verhalten erhalten. Vorschau und tatsächliche Speicherung sind getrennt; bereits gespeicherte Quellen bleiben unangetastet. Ausdrücklich zugeordnete Portionen sind im Ergebnis sichtbar.

Unklare Anwesenheit, ungeeignete Gerichte oder fehlende Quellen verhindern die Vorausplanung. Kalenderstände können sich später ändern und werden beim nächsten Planungsvorgang neu geprüft. Eine Buchung bestätigt keine tatsächlich vorhandenen Reste.

Nach dem HACS-Update Home Assistant neu starten und den Systemprompt auf Version 2.8 aktualisieren. Konfiguration und bestehende Menüs bleiben erhalten.
