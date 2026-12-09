Cypress.Commands.add('interceptConfig', (overrides) => {
  return cy.request('GET', `${Cypress.env('apiEndpoint')}gn_commons/config`).then((response) => {
    const config = response.body;
    const confOverrides = overrides || {};
    const mockedConfig = {
        ...config,
        ...confOverrides,
    };
    
    return cy.intercept('GET', '**/gn_commons/config*', mockedConfig).as('config');
  });
});
