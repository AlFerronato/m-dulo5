

from itertools import product, combinations, permutations

operating_systems = ["Windows", "Linux", "macOS"]
browsers = ["Chrome", "Firefox", "Safari", "Edge"]
languages = ["English", "Portuguese", "Spanish"]
authentication = ["Password", "SSO"]

alternativa = [True, False]

all_tests = []

for os in operating_systems:
    for browser in browsers:
        for language in languages:
            for auth in authentication:
                for notifications in alternativa:
                    for export in alternativa:
                        for analytics in alternativa:
                            for offline in alternativa:
                                test = (
                                    os,
                                    browser,
                                    language,
                                    auth,
                                    notifications,
                                    export,
                                    analytics,
                                    offline
                                )
                                all_tests.append(test)

assert len(all_tests) == len(set(all_tests))

valid_tests = []

for test in all_tests:
    os, browser, language, auth, notifications, export, analytics, offline = test

    if browser == "Safari" and os != "macOS":
        continue

    if auth == "SSO" and offline == True:
        continue

    if export == True and analytics == False:
        continue

    valid_tests.append(test)

assert len(all_tests) == 1152
assert len(valid_tests) == 540

safari_tests = []

for test in all_tests:
    os, browser, language, auth, notifications, export, analytics, offline = test

    if browser == "Safari" and os != "macOS":
        continue

    safari_tests.append(test)

assert len(safari_tests) == 960

export_tests = []

for test in all_tests:
    os, browser, language, auth, notifications, export, analytics, offline = test

    if export == True and analytics == False:
        continue

    export_tests.append(test)

assert len(export_tests) == 864

sso_tests = []

for test in all_tests:
    os, browser, language, auth, notifications, export, analytics, offline = test

    if auth == "SSO" and offline == True:
        continue

    sso_tests.append(test)

assert len(sso_tests) == 864

feature_names = ["Notifications", "Export", "Analytics", "Offline Mode"]

all_tests_product = []

for test in product(
    operating_systems,
    browsers,
    languages,
    authentication,
    alternativa,
    alternativa,
    alternativa,
    alternativa
):
    all_tests_product.append(test)

assert len(all_tests_product) == 1152
assert set(all_tests) == set(all_tests_product)

feature_combinations = list(combinations(feature_names, 2))
feature_permutations = list(permutations(feature_names, 2))

assert len(feature_combinations) == 6
assert len(feature_permutations) == 12
