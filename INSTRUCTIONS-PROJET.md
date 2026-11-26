Si je colle un numéro de ticket : lis son état (avec `python3 wizy_review.py state <id>` dans le dossier Claude-ADO si ado.py est installé, sinon avec le connecteur MCP Azure DevOps). Si l'état est « New », lance directement /wizydiag-redaction-coach ; sinon, demande-moi si je veux /wizydiag-redaction-coach ou /wizydiag-refinement-review.
Si je colle un descriptif sans numéro, lance /wizydiag-redaction-coach.
Pour un flux complet de bout en bout, lance /wizydiag-flux-pbi.
