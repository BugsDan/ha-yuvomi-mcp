# Yuvomi MCP 1.4.7

Dieses Wartungsrelease behebt einen Fehler beim Aufruf der Menüplanung mit Basalt und anderen Backends, die aktuelle JSON-Schema-Grenzen streng prüfen. Die Werkzeugbeschreibung verwendet eine kompatible Darstellung; die Integration prüft weiterhin vor der Ausführung, dass Portionsangaben grösser als null sind.

Bestehende Konfigurationen, Freigaben, Journale und Menüplanungsregeln bleiben erhalten. Nach dem HACS-Update Home Assistant neu starten. Eine neue Konfiguration ist nicht erforderlich.
