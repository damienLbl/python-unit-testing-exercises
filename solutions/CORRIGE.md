# Answer key

Read only after trying. The model tests are in `tests_modeles/test_modeles.py`.

| Function | Verdict | The bug | The test that finds it |
|---|---|---|---|
| `est_majeur` | BUG | `>` instead of `>=` | age 18 |
| `prix_ttc` | OK | | |
| `compter_voyelles` | BUG | ignores uppercase letters | `"AEIOUY"` |
| `maximum` | BUG | starts from 0 | a list of negative numbers |
| `est_palindrome` | OK | | |
| `moyenne` | OK | | |
| `borner` | OK | | |
| `frais_livraison` | BUG | express is not charged when shipping is free | 50 euros, FR, express |
| `mention` | OK | | |
| `est_bissextile` | OK | | |
| `type_triangle` | BUG | never compares the first and third sides | `(3, 4, 3)` |
| `mot_de_passe_valide` | OK | | |
| `appliquer_voucher` | BUG | the total can become negative | 5 euros with `MOINS10` |
| `CompteBancaire` | BUG | a refused transfer still credits the recipient | check both balances after the refusal |
| `utiliser_voucher` | BUG | refused on the expiry day itself | `aujourdhui == expire_le` |
| `fusionner_intervalles` | BUG | an interval contained in another one shortens it | `[(1, 10), (2, 3)]` |
| `compresser` | OK | | |
| `classement` | OK | | |
| `Connexion` | BUG | a success does not reset the counter | 2 failures, success, 2 failures |
| `envoyer_rappels` | OK | | |
