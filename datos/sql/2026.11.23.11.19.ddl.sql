create table geos(
    id int auto_increment,
    lat decimal(6,4) not null,
    lng decimal(6,4) not null,

    constraint pk_geos primary key(id)
)COMMENT = " Tabla geo de json placeholder";



create table addresses(
    id int auto_increment,
    street varchar(100)not null,
    suite varchar (50) not null,
    city varchar (50) not null,
    zipcode varchar(20) not null,
    geo integer not null,

    constraint pk_adresses primary key(id),
    constraint fk_adresses_geo foreign key (geo) references geos(id)


) COMMENT = "Tabla de adresses de usuarios";

create table companies(
    id int auto_increment,
    name varchar(100) not null,
    catchPhrase text not null,
    bs varchar(100) not null,

    constraint pk_companies primary key(id)
) COMMENT = "Tabla de compañias donde trabajan los usuarios de json placeholder";


create table users(
    id int auto_increment,
    name varchar(30) not null,
    username varchar(30) not null,
    email varchar(255) not null,
    address integer not null,
    phone varchar(15) not null,
    website varchar (255) not null,
    company int not null,

    constraint pk_users primary key(id),
    constraint fk_users_adresses foreign key(address) references adresses(id),
    constraint fk_users_company foreign key(company) references companies(id)
)COMMENT = "Tabla de usuarios de json Placeholder";



create table posts(
    id int auto_increment,
    title varchar(100) not null,
    body text not null,
    userId int not null,
    
    constraint pk_posts primary key (id),
    constraint fk_posts_users foreign key (userId) references users (id)
)COMMENT = "Tabla de publicaciones de json placeholder";

create table comments(
    postId int not null,
    id int auto_increment,
    name varchar(100) not null,
    email int not null,
    body text not null,

    constraint pk_comments primary key(id),
    constraint fk_comments_posts foreign key (postId) references posts(id),
    constraint fk_comments_user foreign key (email) references users(id) 
)COMMENT = "Tabla de comentarios json placeholder";

create table albums(
    userId int not null,
    id int auto_increment,
    title varchar(30),

    constraint pk_albums primary key(id),
    constraint fk_albums_users foreign key (userId) references users(id)
)COMMENT = "Tabla de comentarios json placeholder";

create table photos(
    albumId int not null,
    id int auto_increment,
    title varchar(50) not null,
    url varchar(60) not null,
    thumbnailUrl varchar(60) not null,

    constraint pk_photos primary key(id),
    constraint fk_photos_albums foreign key (albumId) references albums (id)
) COMMENT = "Tabla de photos relacionada con su albun";


create table todos(
    userId int not null,
    id int auto_increment,
    title varchar(100),
    completed boolean not null default 0,

    constraint pk_todos primary key (id),
    constraint pk_todos_users foreign key references users (id)
)COMMENT = "Tabla de todos jsonplaceholder";

-- hola