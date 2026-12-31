#!/bin/bash
# Puts the pages in site/public online at masterreference.web.app. Run it in Cloud Shell of the project master-reference-quiz.
set -e
rm -rf ~/mrsite
git clone -q --depth 1 --filter=blob:none --sparse https://github.com/otusemmanuel-stack/master-reference-content.git ~/mrsite
cd ~/mrsite
git sparse-checkout set site
cd site
ls public
firebase deploy --only hosting --project master-reference-quiz
