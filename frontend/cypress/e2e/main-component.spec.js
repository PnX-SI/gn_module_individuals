import '../support/commands';

describe('Individuals main component', () => {
  beforeEach(() => {
    cy.geonatureLogin();
    cy.interceptConfig({
      DEFAULT_LANGUAGE: "fr"
    });
    cy.visit('/#/');
    cy.wait('@config');
  });
  
  it('access module from sidebar', () => {
    cy.get("[data-qa=gn-sidenav-link-INDIVIDUALS]").should('be.visible').click();
    
    cy.get("[data-qa=individuals-nav]").should('contain', 'Individus');
    cy.get("[data-qa=observations-nav]").should('contain', 'Observations');
    cy.get("[data-qa=equipment-nav]").should('contain', 'Equipements de suivi');
  });

  it('check individual page content', () => {
    cy.get('[data-qa="gn-sidenav-link-INDIVIDUALS"]').should('be.visible').click();

    cy.get('[data-qa="datatable"]').should('be.visible').should('be.visible');

    cy.get('.leaflet-points-pane > .leaflet-zoom-animated').should('be.visible');
  });
});