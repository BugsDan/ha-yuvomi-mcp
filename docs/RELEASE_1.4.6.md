# Yuvomi MCP 1.4.6 – lokaler Entwicklungskandidat

Vollständige Periodenabfragen, eindeutige Wochentage, stabile Auswahl gleichwertiger Einkaufsartikel und gezielte Menüänderungen. Löschungen zeigen betroffene Mitnahmeportionen und verwenden das Ausführungsjournal. Lieblingsrezepte sind Vorschläge für die Modellplanung.

Ein Update vor der vollständigen HA-Abnahme und Testsicherung nicht produktiv installieren. Bei einem Downgrade können DELETE-Journalvorgänge mit älteren Integrationsversionen unverträglich sein; vorher Journal und Konfiguration sichern. Änderungen externer Clients können weiterhin zwischen Prüfung und Schreiben auftreten.

Vorhandene Profile bleiben bestehen; Lieblingsrezepte sind optionale Vorlieben und erfordern vorhandene Rezept-IDs. In der Kalenderregel können Wochentage für den Kalender direkt ausgewählt werden; die Auswahl gilt für alle Regeln dieses Kalenders. Speichern übernimmt den Entwurf.

Eine explizite Menüersetzung kann die bisherige, sicher gespeicherte Gesamtportionszahl erhalten oder eine ausdrücklich genannte Gesamtzahl übernehmen; diese enthält Mitnahmeportionen. Ohne eindeutige vorherige Zahl nachfragen. Fachliche Regelkonflikte benötigen eine explizite Bestätigung; das Modell übermittelt diese Bestätigung, die Integration kann das Gespräch nicht unabhängig nachprüfen.

Eine ausdrücklich angeforderte Löschung nutzt delete_day und save_menu_plan mit leeren assignments. Die Vorschau und das Ergebnis zeigen betroffene Mitnahmeportionen bzw. abhängige Alt-Mahlzeiten; diese werden nicht automatisch korrigiert. Der Zustand nach einem Timeout wird über das Journal geprüft und nie blind wiederholt.

Lokale Abnahme: vollständige Python-Tests, Ruff, Format- und Repositoryprüfung. Echter Home-Assistant-2026.10.2-Test, HACS und hassfest müssen vor produktiver Freigabe in Linux-CI nachgeholt werden; die Windows-Umgebung überspringt zwei HA-Module.
