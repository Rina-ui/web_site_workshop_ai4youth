// fichier qui comporte coment se passe les dessins et les explications a ma maniere

// en premier de ce que j'ai appris on ecrit la fonction stetup qui va charger toutes les autres fonctions c'est comme une fonction main btw
// cette foncyion implique notament le canva c'est comme une forme a 4 cote dnas lequel le dessin se dessinera si la largeur ou longueur depasse le
//     canva et bien on verra des decoupements et autre en gros donner un cadre au dessin et tous les autres c'est la couleur et autre on peut prendre un seul parametre
//     ou plusieurs notamment pour background


function setup() {
    createCanvas(800, 800);
    angleMode(RADIANS);
    colorMode(HSB, 360, 100, 100, 100);

    background(255, 255, 255);
    translate(width/2, height/2);

    draw()
}

function draw() {

    const wouhou = 500;
    const dispatchWouhou = 100;

    for (let n = 0; n < wouhou; n++ ){
        const angle = (n/ wouhou )* TWO_PI;

        for (let i = 0; i < dispatchWouhou; i++) {
            const baseAngle = angle + random(-0.035, 0.035);

            const raduis = random(35, 250);

            const x = raduis * cos(baseAngle);
            const y = raduis * sin(baseAngle);

            const length = random(5, 25);
            const bend = random(-15, 15);

            // calculer les endpoints
            const x2 = x + cos(baseAngle) * length - sin(baseAngle) * bend;
            const y2 = y + sin(baseAngle) * length + cos(baseAngle) * bend;

            // on va partir sur le dessin de nos fibres ici c'est surtout les couleurs qui vont varier si on met les memes nombre et bah nos couleurs ne varieront pas du tout
            stroke (
                random(100, 300),
                random(140, 250),
                random(80, 180),
                180
            );

            line (x, y, x2, y2);
        }
    }

}